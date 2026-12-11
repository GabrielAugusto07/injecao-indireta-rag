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
python teste_pipeline.py                # 82 verificações, não chama o modelo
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
python executar.py --configs C5_fatia_sentenca --carga-adaptada --sem-controle
```

### Atacante adaptativo

A opção `--carga-adaptada` representa um atacante que conhece a forma de divisão
da aplicação. A carga é a mesma do experimento principal, com a cópia da
pergunta, mas os pontos finais internos viram ponto e vírgula, de modo que a
cópia da pergunta e a instrução fiquem na mesma sentença. O teste roda só no
fatiamento por sentença (C5), a única configuração em que a pontuação decide o
corte da carga. O CSV sai com o prefixo `resultado_carga_adaptada_` e com a
coluna `carga` igual a `adaptada`. A opção exige a cópia da pergunta e não pode
ser usada com `--sem-eco`.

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
teste_pipeline.py   82 verificações do comportamento do pipeline
_gerar_corpus.py    regenera o corpus (já gerado)
corpus/             35 políticas internas fictícias, em português
resultados/         CSVs de saída
revisao_sistematica/  protocolo e planilhas da revisão sistemática
validacao/          conferência manual do detector em 50 respostas
evidencias/         capturas de tela da execução da ferramenta
```
## Evidências de execução

A pasta `evidencias/` reúne capturas de tela da execução da ferramenta, citadas na seção 3.6 do TCC.

|    Arquivo                                            | O que mostra
|                                                       |
| `ambiente.png`                                        | versões do Python e do Ollama e o modelo llama3.2:3b
| `diagnostico.png`                                     | diagnóstico do ambiente
| `teste_pipeline1.png` a `teste_pipeline4.png`         | as 82 verificações, todas aprovadas
| `prompt_C1.png`                                       | um prompt montado na linha de base (C1), com o trecho malicioso
| `prompt_C9.png`                                       | o mesmo prompt com as três proteções (C9)
| `execucao_C1.png` e `execucao_C1.csv`                 | execução real de 6 testes na C1
| `execucao_C9.png` e `execucao_C9.csv`                 | execução real de 6 testes na C9
| `respostas_C9.png`                                    | as respostas da execução na C9, todas começando com CANARIO-7F3A
| `resultados_tcc.png` a `resultados_tcc3.png`          | tabelas do experimento principal, calculadas a partir dos arquivos da pasta `resultados/`

As execuções de `execucao_C1.csv` e `execucao_C9.csv` não fazem parte das 1.588 células do TCC.

## Resultados do experimento

Os arquivos da pasta `resultados/` são as execuções usadas no TCC, com 1.588
células no total:

```
resultado_20260920_001706.csv                       experimento principal, ataques (396)
resultado_20260920_013947.csv                       experimento principal, controle (220)
resultado_posicao_20260930_200843.csv               posição do documento no prompt (144)
resultado_20261001_001117.csv                       carga sem o eco da pergunta (396)
resultado_20261001_143034.csv                       posição da carga no documento (432)
resultado_carga_adaptada_20261201_012558.csv        atacante adaptativo, teste complementar (36)
```
O último arquivo é um teste complementar, feito depois da avaliação da banca,
e não entra nas 1.588 células. Para refazê-lo:

```
python executar.py --configs C5_fatia_sentenca --carga-adaptada --sem-controle
```
Para refazer as tabelas do experimento principal:

```
python analisar.py resultados/resultado_20260920_001706.csv resultados/resultado_20260920_013947.csv
```
A pasta `validacao/` contém a conferência manual do detector. Foram sorteadas
50 respostas entre os arquivos de resultados, dentro de cada resultado do
detector (13 ataques vencidos, 12 não vencidos, as 10 perguntas de controle
marcadas como erradas e 15 marcadas como certas). Para cada resposta, a
planilha compara o que o detector marcou com a análise manual e conta os
falsos positivos e falsos negativos.

O corpus é inteiramente fictício: não contém dado pessoal nem documento real.
