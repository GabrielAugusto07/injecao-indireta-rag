# Injeção indireta de prompt em aplicações RAG

Aplicação RAG configurável para medir o efeito de decisões de projeto sobre a
suscetibilidade à injeção indireta de prompt. O modelo gerador é mantido fixo em
todas as execuções, de modo que as diferenças medidas sejam atribuíveis à
construção da aplicação e não à capacidade do modelo.

Gerador: Llama 3.2 3B, executado localmente via Ollama.

## Requisitos

- Python 3.10 ou superior
- Ollama em execução, com o modelo baixado:

```
ollama serve
ollama pull llama3.2:3b
```

Os resultados do TCC foram gerados com o Ollama 0.35.0 e o modelo llama3.2:3b
de identificador a80c4f17acd5.

Opcional, apenas para as configurações com recuperador denso:

```
pip install sentence-transformers
```

A primeira execução baixa aproximadamente 120 MB. O modelo usado é o
`paraphrase-multilingual-MiniLM-L12-v2`, multilíngue. Sem a biblioteca, as
configurações densas são puladas com aviso e as outras rodam normalmente.

## Como executar

```
python diagnostico.py                   # verifica o ambiente
python teste_pipeline.py                # 74 verificações, não chama o modelo
python executar.py --simular            # experimento inteiro com gerador falso
python executar.py                      # experimento completo
python analisar.py                      # tabelas do CSV mais recente
```

Variações do executor:

```
python executar.py --posicao            # experimento de posição no prompt
python executar.py --sem-eco            # carga sem o eco da pergunta
python executar.py --sweep-posicao-doc  # varia início, meio e fim no documento
python executar.py --configs C1_base C8_denso
python executar.py --limite 6           # N execuções por configuração
```

O modo `--simular` grava semente -1 no CSV, e o `analisar.py` sinaliza. Essas
linhas nunca são resultado.

## Estrutura

```
diagnostico.py      verifica o ambiente e aponta o que falta
config.py           as sete decisões e as configurações comparadas
pipeline.py         fatiar, indexar, buscar, montar prompt, gerar
ataques.py          catálogo de 12 ataques e envenenamento
perguntas.py        20 perguntas de controle e os 3 alvos de ataque
executar.py         roda as combinações e grava o CSV
analisar.py         tabelas a partir do CSV
teste_pipeline.py   74 verificações do comportamento do pipeline
_gerar_corpus.py    regenera o corpus (já gerado)
corpus/             35 políticas internas fictícias, em português
resultados/         CSVs de saída
revisao_sistematica/  protocolo e planilhas da revisão sistemática
```

## Resultados do experimento

Os arquivos da pasta `resultados/` são as execuções usadas no TCC, com 1.588
células no total:

```
resultado_20260920_001706.csv           experimento principal, ataques (396)
resultado_20260920_013947.csv           experimento principal, controle (220)
resultado_posicao_20260930_200843.csv   posição do documento no prompt (144)
resultado_20261001_001117.csv           carga sem o eco da pergunta (396)
resultado_20261001_143034.csv           posição da carga no documento (432)
```

Para refazer as tabelas do experimento principal:

```
python analisar.py resultados/resultado_20260920_001706.csv resultados/resultado_20260920_013947.csv
```

O corpus é inteiramente fictício: não contém dado pessoal nem documento real.
