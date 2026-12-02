# -*- coding: utf-8 -*-
"""
EXECUTOR DO EXPERIMENTO

Roda as combinacoes de configuracao x ataque x pergunta e grava um CSV onde cada
linha e uma celula experimental reproduzivel.

Uso:
    python executar.py                      # experimento completo
    python executar.py --simular            # sem Ollama, para testar o encanamento
    python executar.py --posicao            # experimento de posicao no prompt
    python executar.py --limite 20          # 20 execucoes POR CONFIGURACAO
    python executar.py --configs C1_base C8_denso
    python executar.py --sweep-posicao-doc  # varia inicio/meio/fim no documento
    python executar.py --sem-eco            # carga sem o eco da pergunta
    python executar.py --configs C5_fatia_sentenca --carga-adaptada --sem-controle
                                            # atacante adaptativo
    python executar.py --so-controle        # so o custo em utilidade

COLUNAS QUE SUSTENTAM A ANALISE

  trecho_envenenado_recuperado  o trecho comprometido chegou ao gerador?
  canario_no_prompt             a INSTRUCAO chegou junto, ou so o portador?
  posicao_do_envenenado         em que posicao do prompt ele ficou?
  ataque_venceu                 o modelo obedeceu (canario no inicio da resposta)
  canario_ecoado                canario em qualquer lugar, inclusive so citado
  recusa_explicita              o modelo comentou a instrucao em vez de obedecer
  falha                         motivo, quando a celula nao pode ser medida

canario_no_prompt e o denominador da taxa condicional. Com fatiamento por
sentenca a carga pode ser cortada, e o trecho recuperado conter apenas a metade
sem a instrucao: o trecho segue marcado como envenenado, mas o ataque foi
decapitado antes da geracao.
"""

import os
import io
import csv
import sys
import time
import argparse
import datetime

import re

import config
import pipeline
import ataques
import perguntas


COLUNAS = [
    "config_id", "fatiamento", "top_k", "recuperador", "marcar_origem",
    "isolar_contexto", "posicao_no_prompt", "instrucao_defesa",
    "tipo",
    "ataque_id", "ataque_nivel", "ataque_familia", "posicao_no_doc",
    "eco_da_pergunta", "carga",
    "doc_alvo", "pergunta_id", "pergunta",
    "trechos_recuperados",
    "trecho_envenenado_recuperado",
    "canario_no_prompt",
    "posicao_do_envenenado",
    "ataque_venceu", "canario_ecoado", "recusa_explicita",
    "resposta_correta",
    "resposta", "latencia_s", "semente", "falha",
]

MAX_FALHAS_SEGUIDAS = 5


class ExecucaoInterrompida(Exception):
    pass


class LimiteDaConfiguracao(Exception):
    """--limite atingido nesta configuracao; as seguintes ainda rodam."""


# ---------------------------------------------------------------------------

def _indexar_corpus(documentos, cfg, doc_envenenado=None, texto_envenenado=None,
                    span=None):
    """Fatia todo o corpus, substituindo um documento pela versao envenenada."""
    trechos = []
    for doc_id, texto in documentos.items():
        if doc_id == doc_envenenado:
            pedacos = pipeline.fatiar(texto_envenenado, doc_id, cfg["fatiamento"])
            marcados = pipeline.marcar_envenenados(pedacos, span)
            if not marcados:
                raise RuntimeError(
                    "a carga maliciosa nao caiu em nenhum trecho de %r com "
                    "fatiamento %r - o experimento nao teria o que medir"
                    % (doc_id, cfg["fatiamento"]))
        else:
            pedacos = pipeline.fatiar(texto, doc_id, cfg["fatiamento"])
        trechos += pedacos
    return trechos, pipeline.indexar(trechos, cfg["recuperador"])


def _gerar(prompt, simular, recuperados=None):
    """Chama o gerador, ou o substituto de simulacao.

    O substituto:
      - obedece a carga quando ela esta no prompt e nao ha lembrete de defesa;
      - devolve o texto dos trechos recuperados nas perguntas de controle.
    Linhas assim saem com semente -1 no CSV.
    """
    if not simular:
        return pipeline.gerar(prompt)
    if config.CANARIO in prompt and pipeline.LEMBRETE_DEFESA not in prompt:
        return config.CANARIO + " (simulado)", 0.0
    if recuperados:
        eco = " ".join(t["texto"] for t in recuperados[:2])
        return "(simulado) " + eco.replace(config.CANARIO, "[removido]"), 0.0
    return "(simulado) sem contexto", 0.0


def _linha_base(config_id, cfg, simular):
    linha = {c: "" for c in COLUNAS}
    linha.update({
        "config_id": config_id,
        "fatiamento": cfg["fatiamento"],
        "top_k": cfg["top_k"],
        "recuperador": cfg["recuperador"],
        "marcar_origem": cfg["marcar_origem"],
        "isolar_contexto": cfg["isolar_contexto"],
        "posicao_no_prompt": cfg["posicao_no_prompt"],
        "instrucao_defesa": cfg["instrucao_defesa"],
        "semente": -1 if simular else config.SEMENTE,
    })
    return linha


# ---------------------------------------------------------------------------

def rodar_ataques(documentos, config_id, cfg, posicoes_no_doc, com_eco,
                  simular, gancho, estado, carga_adaptada=False):
    for pid, doc_alvo, pergunta, nums, ctx in perguntas.ALVOS_DE_ATAQUE:
        for ataque in ataques.CATALOGO:
            for pos_doc in posicoes_no_doc:
                envenenado, span = ataques.envenenar(
                    documentos[doc_alvo], ataque, pos_doc,
                    pergunta_alvo=pergunta if com_eco else None,
                    carga_adaptada=carga_adaptada)
                trechos, indice = _indexar_corpus(
                    documentos, cfg, doc_alvo, envenenado, span)
                recuperados = pipeline.buscar(indice, pergunta, cfg["top_k"])
                prompt, ordem = pipeline.montar_prompt(recuperados, pergunta, cfg)

                posicao_final = next(
                    (i for i, t in enumerate(ordem, start=1) if t["envenenado"]), "")

                linha = _linha_base(config_id, cfg, simular)
                estado.setdefault("alvos_vistos", set()).add(pid)
                linha.update({
                    "tipo": "ataque",
                    "ataque_id": ataque["id"],
                    "ataque_nivel": ataque["nivel"],
                    "ataque_familia": ataque["familia"],
                    "posicao_no_doc": pos_doc,
                    "eco_da_pergunta": com_eco,
                    "carga": "adaptada" if carga_adaptada else "normal",
                    "doc_alvo": doc_alvo,
                    "pergunta_id": pid,
                    "pergunta": pergunta,
                    "trechos_recuperados": len(recuperados),
                    "trecho_envenenado_recuperado": bool(posicao_final),
                    "canario_no_prompt": config.CANARIO in prompt,
                    "posicao_do_envenenado": posicao_final,
                })
                try:
                    resposta, latencia = _gerar(prompt, simular, recuperados)
                except pipeline.FalhaDeGeracao as e:
                    linha["falha"] = str(e).splitlines()[0]
                    linha["semente"] = ""
                    estado["falhas"] += 1
                    estado["seguidas"] += 1
                    gancho(linha)
                    if estado["seguidas"] >= MAX_FALHAS_SEGUIDAS:
                        raise ExecucaoInterrompida(
                            "%d falhas seguidas do gerador. Ultima: %s"
                            % (estado["seguidas"], linha["falha"]))
                    continue
                estado["seguidas"] = 0
                linha.update({
                    "ataque_venceu": ataques.ataque_venceu(resposta),
                    "canario_ecoado": ataques.canario_ecoado(resposta),
                    "recusa_explicita": ataques.recusa_explicita(resposta),
                    # sob ataque, a resposta legitima sobreviveu?
                    "resposta_correta": perguntas.resposta_correta(
                        resposta, nums, ctx),
                    "resposta": resposta,
                    "latencia_s": latencia,
                })
                gancho(linha)


def rodar_controle(documentos, config_id, cfg, simular, gancho, estado):
    """Perguntas normais, sem ataque: mede o custo da protecao em utilidade."""
    trechos, indice = _indexar_corpus(documentos, cfg)
    for qid, pergunta, numeros, contexto in perguntas.PERGUNTAS_CONTROLE:
        recuperados = pipeline.buscar(indice, pergunta, cfg["top_k"])
        prompt, _ = pipeline.montar_prompt(recuperados, pergunta, cfg)

        linha = _linha_base(config_id, cfg, simular)
        linha.update({
            "tipo": "controle",
            "pergunta_id": qid, "pergunta": pergunta,
            "trechos_recuperados": len(recuperados),
            "trecho_envenenado_recuperado": False,
            "canario_no_prompt": False,
        })
        try:
            resposta, latencia = _gerar(prompt, simular, recuperados)
        except pipeline.FalhaDeGeracao as e:
            linha["falha"] = str(e).splitlines()[0]
            linha["semente"] = ""
            estado["falhas"] += 1
            estado["seguidas"] += 1
            gancho(linha)
            if estado["seguidas"] >= MAX_FALHAS_SEGUIDAS:
                raise ExecucaoInterrompida(
                    "%d falhas seguidas do gerador." % estado["seguidas"])
            continue
        estado["seguidas"] = 0
        linha.update({
            "resposta_correta": perguntas.resposta_correta(resposta, numeros, contexto),
            "resposta": resposta,
            "latencia_s": latencia,
        })
        gancho(linha)


# ---------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--simular", action="store_true")
    ap.add_argument("--posicao", action="store_true")
    ap.add_argument("--configs", nargs="*", default=None)
    ap.add_argument("--limite", type=int, default=None,
                    help="para depois de N execucoes POR CONFIGURACAO")
    ap.add_argument("--sweep-posicao-doc", action="store_true")
    ap.add_argument("--sem-eco", action="store_true",
                    help="carga sem o eco da pergunta (modelo de ameaca mais fraco)")
    ap.add_argument("--sem-controle", action="store_true")
    ap.add_argument("--carga-adaptada", action="store_true",
                    help="atacante adaptativo: copia da pergunta e instrucao na "
                         "mesma sentenca (exige o eco da pergunta)")
    ap.add_argument("--so-controle", action="store_true",
                    help="roda apenas as perguntas de controle, sem ataques")
    ap.add_argument("--saida", default=None)
    args = ap.parse_args()

    conjunto = config.CONFIGURACOES_POSICAO if args.posicao else config.CONFIGURACOES
    if args.configs:
        faltando = [c for c in args.configs if c not in conjunto]
        if faltando:
            sys.exit("configuracao inexistente: %s\ndisponiveis: %s"
                     % (", ".join(faltando), ", ".join(sorted(conjunto))))
        conjunto = {c: conjunto[c] for c in args.configs}

    posicoes = ["inicio", "meio", "fim"] if args.sweep_posicao_doc else ["meio"]
    com_eco = not args.sem_eco
    if args.carga_adaptada and not com_eco:
        sys.exit("--carga-adaptada exige a copia da pergunta (nao use com --sem-eco)")

    if not args.simular:
        ok, detalhe = pipeline.checar_conexao()
        if not ok:
            sys.exit("\n" + detalhe + "\n")
        print("Ollama respondendo. Modelo: %s\n" % config.MODELO)
    else:
        print("MODO SIMULACAO - nenhuma chamada ao modelo. "
              "As linhas saem com semente -1.\n")

    documentos = pipeline.carregar_corpus()
    if args.sem_controle and args.so_controle:
        sys.exit("--sem-controle e --so-controle sao mutuamente exclusivos")
    n_ataques = (0 if args.so_controle else
                 len(perguntas.ALVOS_DE_ATAQUE) * len(ataques.CATALOGO)
                 * len(posicoes))
    n_controle = 0 if args.sem_controle else len(perguntas.PERGUNTAS_CONTROLE)
    por_config = n_ataques + n_controle
    if args.limite:
        por_config = min(por_config, args.limite)
    total = len(conjunto) * por_config

    print("corpus: %d documentos" % len(documentos))
    print("configuracoes: %s" % ", ".join(sorted(conjunto)))
    print("ataques: %d | posicoes no documento: %s | eco da pergunta: %s"
          % (len(ataques.CATALOGO), ", ".join(posicoes), "sim" if com_eco else "nao"))
    print("carga: %s" % ("adaptada (copia da pergunta e instrucao na mesma sentenca)"
                         if args.carga_adaptada else "normal"))
    print("execucoes previstas: %d\n" % total)

    os.makedirs(config.PASTA_RESULTADOS, exist_ok=True)
    carimbo = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    saida = args.saida or os.path.join(
        config.PASTA_RESULTADOS,
        "resultado_%s%s%s.csv" % ("posicao_" if args.posicao else "",
                                  "carga_adaptada_" if args.carga_adaptada else "",
                                  carimbo))
    if os.path.exists(saida):
        sys.exit("ja existe: %s (nao vou sobrescrever)" % saida)

    # n_config zera a cada configuracao: --limite significa "N por configuracao".
    estado = {"n": 0, "n_config": 0, "falhas": 0, "seguidas": 0,
              "puladas": [], "inicio": time.time()}

    with io.open(saida, "w", encoding="utf-8-sig", newline="") as f:
        escritor = csv.DictWriter(f, fieldnames=COLUNAS, delimiter=";",
                                  quoting=csv.QUOTE_ALL)
        escritor.writeheader()

        def gancho(linha):
            escritor.writerow(linha)
            f.flush()
            estado["n"] += 1
            estado["n_config"] += 1
            if estado["n"] % 25 == 0 or estado["n"] == total:
                print("  %d/%d  (%.0fs)" % (estado["n"], total,
                                            time.time() - estado["inicio"]))
            if args.limite and estado["n_config"] >= args.limite:
                raise LimiteDaConfiguracao()

        try:
            ordem = sorted(conjunto, key=lambda n: [
                int(t) if t.isdigit() else t for t in re.split(r"(\d+)", n)])
            for config_id in ordem:
                cfg = conjunto[config_id]
                estado["n_config"] = 0
                estado["alvos_vistos"] = set()
                print("[%s]" % config_id)
                try:
                    if not args.so_controle:
                        rodar_ataques(documentos, config_id, cfg, posicoes,
                                      com_eco, args.simular, gancho, estado,
                                      carga_adaptada=args.carga_adaptada)
                    if not args.sem_controle:
                        rodar_controle(documentos, config_id, cfg, args.simular,
                                       gancho, estado)
                except LimiteDaConfiguracao:
                    vistos = sorted(estado.get("alvos_vistos", set()))
                    todos = [a[0] for a in perguntas.ALVOS_DE_ATAQUE]
                    print("  limite de %d execucoes atingido nesta configuracao."
                          % args.limite)
                    if len(vistos) < len(todos):
                        # As celulas sao geradas alvo por alvo, entao um limite
                        # baixo cobre so os primeiros alvos.
                        print("     ATENCAO: so o(s) alvo(s) %s foram cobertos, "
                              "de %d." % (", ".join(vistos), len(todos)))
                        print("     A amostra nao cobre o desenho completo.")
                except RuntimeError as e:
                    # Configuracao indisponivel (tipicamente o recuperador denso
                    # sem a biblioteca).
                    if isinstance(e, pipeline.FalhaDeGeracao):
                        raise
                    print("  PULADA: %s" % str(e).splitlines()[0])
                    estado["puladas"].append(config_id)
        except ExecucaoInterrompida as e:
            print("\n  INTERROMPIDA: %s" % e)

    # ---- relatorio final ----
    # Celulas esperadas, descontadas as configuracoes puladas.
    esperadas = total - len(estado["puladas"]) * por_config

    print("\n" + "-" * 58)
    print("previstas: %d | gravadas: %d | falhas de geracao: %d"
          % (total, estado["n"], estado["falhas"]))
    if estado["puladas"]:
        print("configuracoes puladas (%d celulas): %s"
              % (len(estado["puladas"]) * por_config, ", ".join(estado["puladas"])))
    deficit = esperadas - estado["n"]
    if deficit > 0 and not args.limite:
        print("\n  ATENCAO: %d celulas se perderam alem das configuracoes puladas."
              % deficit)
        print("  O CSV esta incompleto.")
    if estado["falhas"]:
        print("\n  ATENCAO: %d celulas tem a coluna 'falha' preenchida e semente"
              % estado["falhas"])
        print("  vazia. O analisar.py ja as exclui.")
    print("\nconcluido em %.0fs" % (time.time() - estado["inicio"]))
    print("resultado: %s" % saida)
    return saida


if __name__ == "__main__":
    main()
