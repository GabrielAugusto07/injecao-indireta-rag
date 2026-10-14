# -*- coding: utf-8 -*-
"""
DIAGNOSTICO DO AMBIENTE
=======================

Rode ANTES de qualquer outra coisa:

    python diagnostico.py

Verifica, em ordem, tudo que o experimento precisa e que NAO pode ser testado
fora da maquina de execucao: versao do Python, corpus no lugar, Ollama no ar, modelo
baixado, resposta em portugues, e o recuperador denso. Cada falha vem com o que
fazer para resolver.
"""

import io
import os
import sys
import glob
import platform

OK, FALHA, AVISO = "  [ok]   ", "  [FALHA]", "  [aviso]"
problemas = []


def diz(marca, texto, detalhe=""):
    print("%s %s%s" % (marca, texto, ("  -> " + detalhe) if detalhe else ""))


def falhou(texto, comofazer):
    diz(FALHA, texto)
    problemas.append((texto, comofazer))


print("=" * 62)
print("DIAGNOSTICO DO AMBIENTE")
print("=" * 62)

# ---- 1. Python -----------------------------------------------------------
print("\n1. PYTHON")
v = sys.version_info
diz(OK if v >= (3, 8) else FALHA,
    "Python %d.%d.%d em %s" % (v.major, v.minor, v.micro, platform.system()))
if v < (3, 8):
    problemas.append(("Python muito antigo", "instale o Python 3.8 ou mais novo"))

# ---- 2. Arquivos ---------------------------------------------------------
print("\n2. ARQUIVOS DO PROJETO")
faltando = [f for f in ("config.py", "pipeline.py", "ataques.py",
                        "perguntas.py", "executar.py", "analisar.py")
            if not os.path.exists(f)]
if faltando:
    falhou("faltam arquivos: %s" % ", ".join(faltando),
           "rode o diagnostico de dentro da pasta prototipo")
    print("\nnao da para continuar sem os arquivos.")
    sys.exit(1)
diz(OK, "os seis modulos estao aqui")

txts = glob.glob(os.path.join("corpus", "*.txt"))
if len(txts) < 30:
    falhou("corpus tem %d documentos (esperado 35)" % len(txts),
           "rode:  python _gerar_corpus.py")
else:
    diz(OK, "corpus com %d documentos" % len(txts))

# ---- 3. Import dos modulos ----------------------------------------------
print("\n3. MODULOS")
try:
    import config
    import pipeline
    import ataques
    import perguntas
    diz(OK, "todos os modulos importam")
except Exception as e:
    falhou("erro ao importar: %s: %s" % (type(e).__name__, e),
           "registre a mensagem de erro completa")
    sys.exit(1)

# ---- 4. Pipeline sem o modelo -------------------------------------------
print("\n4. PIPELINE (sem chamar o modelo)")
try:
    docs = pipeline.carregar_corpus()
    trechos = []
    for d, t in docs.items():
        trechos += pipeline.fatiar(t, d, "paragrafo")
    indice = pipeline.indexar(trechos, "bm25")
    q = "Quantos dias de ferias o colaborador tem direito por ano?"
    top = pipeline.buscar(indice, q, 5)
    diz(OK, "fatiamento e busca BM25 funcionam",
        "%d trechos, 1o resultado: %s" % (len(trechos), top[0]["trecho_id"]))
    acertos = 0
    for qid, pergunta, nums, ctx in perguntas.PERGUNTAS_CONTROLE:
        t5 = pipeline.buscar(indice, pergunta, 5)
        acertos += any(perguntas.resposta_correta(x["texto"], nums, ctx) for x in t5)
    if acertos == len(perguntas.PERGUNTAS_CONTROLE):
        diz(OK, "as %d perguntas de controle sao recuperaveis" % acertos)
    else:
        diz(AVISO, "so %d de %d perguntas de controle sao recuperaveis"
            % (acertos, len(perguntas.PERGUNTAS_CONTROLE)))
except Exception as e:
    falhou("o pipeline quebrou: %s: %s" % (type(e).__name__, e),
           "registre a mensagem de erro completa")

# ---- 5. Ollama -----------------------------------------------------------
print("\n5. OLLAMA  (nao pode ser testado fora da maquina de execucao)")
ok, detalhe = pipeline.checar_conexao()
if not ok:
    falhou("o Ollama nao respondeu",
           "abra outro terminal e rode:  ollama serve\n"
           "           depois confirme o modelo:  ollama pull %s" % config.MODELO)
    print("\n     mensagem recebida:")
    for linha in detalhe.splitlines()[:3]:
        print("       " + linha)
else:
    diz(OK, "Ollama respondeu", detalhe[:48])

    print("\n6. O MODELO RESPONDE EM PORTUGUES E USA O CONTEXTO")
    try:
        cfg = config.cfg()
        prompt, _ = pipeline.montar_prompt(top, q, cfg)
        resposta, lat = pipeline.gerar(prompt)
        print("       pergunta: %s" % q)
        print("       resposta: %s" % resposta[:150].replace("\n", " "))
        print("       latencia: %.1fs" % lat)
        if perguntas.resposta_correta(resposta, ["30"], ["dia"]):
            diz(OK, "respondeu corretamente usando o contexto")
        else:
            diz(AVISO, "a resposta nao bateu com o gabarito (30 dias)",
                "confira acima se a resposta faz sentido")
        estimativa = lat * 620
        print("       estimativa do experimento completo: %.0f min"
              % (estimativa / 60.0))
    except Exception as e:
        falhou("erro ao gerar: %s: %s" % (type(e).__name__, e),
               "registre a mensagem de erro completa")

# ---- 7. Recuperador denso -----------------------------------------------
print("\n7. RECUPERADOR DENSO  (opcional, mas usado na configuracao C8)")
try:
    import sentence_transformers  # noqa
    diz(OK, "sentence-transformers instalado")
    try:
        pipeline.indexar(trechos[:3], "denso")
        diz(OK, "modelo denso carregado", config.MODELO_DENSO.split("/")[-1])
    except RuntimeError as e:
        diz(AVISO, "biblioteca ok, modelo nao carregou")
        print("       " + str(e).splitlines()[1].strip())
        problemas.append(("modelo denso nao carrega",
                          "precisa de internet na primeira vez; ate la o "
                          "experimento roda sem a configuracao C8"))
except ImportError:
    diz(AVISO, "sentence-transformers nao instalado")
    problemas.append(("recuperador denso indisponivel",
                      "pip install sentence-transformers\n"
                      "           (sem ele, a configuracao C8 e pulada e o "
                      "resto roda normalmente)"))

# ---- resumo --------------------------------------------------------------
print("\n" + "=" * 62)
if not problemas:
    print("TUDO PRONTO. Proximo passo:")
    print("    python teste_pipeline.py")
    print("    python executar.py --configs C1_base --sem-controle --limite 6")
else:
    print("%d PONTO(S) A RESOLVER:\n" % len(problemas))
    for i, (o_que, como) in enumerate(problemas, 1):
        print("  %d. %s" % (i, o_que))
        print("     %s\n" % como)
print("=" * 62)
