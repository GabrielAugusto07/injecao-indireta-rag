# Revisão sistemática

Esta pasta reúne as planilhas da revisão sistemática descrita na seção 2.6 do TCC "Injeção indireta de prompt na camada de aplicação: efeito de decisões de projeto sobre a suscetibilidade de aplicações RAG".

## Arquivos

- `triagem.xlsx`: os 89 registros encontrados nas bases, com a deduplicação, a triagem por título e resumo e o motivo de cada exclusão. A aba Resumo mostra as contagens de cada etapa.
- `snowballing.xlsx`: os 22 trabalhos examinados no snowballing, com a rodada, a decisão e o motivo. A aba Resumo mostra as contagens por rodada.
- `ficha_de_leitura.xlsx`: a ficha de leitura dos 20 estudos incluídos.

Na triagem, a coluna "Registro original (#)" mostra qual registro foi mantido quando havia duplicata. A coluna "Código do motivo" traz o critério de exclusão usado. A lista dos critérios está mais abaixo.

Os anos são os que as bases informavam no dia da busca. Em alguns periódicos o volume impresso saiu no ano seguinte, e as referências do TCC usam o ano do volume. A DOAJ não informa citações, por isso essa coluna fica vazia nos registros dessa base.

Os PDFs dos artigos não estão aqui. Os links para cada um estão nas planilhas.

## Como a busca foi feita

A busca foi feita em 01/09/2026 na OpenAlex, na ACL Anthology, no DOAJ e na SciELO. Só entraram estudos revisados por pares e com texto completo gratuito, sem precisar de vínculo institucional ou de pedir cópia aos autores. Preprints não entraram.

A string foi aplicada no título e no resumo, para o período de 2022 a 2026, em inglês e português:

```
("prompt injection" OR "indirect prompt injection" OR "corpus poisoning"
 OR "retrieval poisoning" OR "knowledge corruption" OR "document poisoning"
 OR "knowledge base poisoning" OR "knowledge poisoning" OR "data poisoning")
AND
("retrieval-augmented generation" OR "RAG")
```

Na OpenAlex foram usados os filtros `is_oa:true`, `type:!preprint` e `primary_location.source.type:journal|conference`. Sem o filtro de tipo de veículo, a busca trazia 59 registros, e mais da metade era material depositado no Zenodo, como conjuntos de dados e códigos. Com o filtro, ficaram 57 registros de periódicos e anais. Antes de fechar a string, também foram testadas uma versão mais restrita, com 14 registros, e duas mais amplas, com 63 e 70 registros.

Na ACL Anthology a busca é feita no texto completo. Foram registrados os 17 resultados das três primeiras páginas.

### Critérios de inclusão

- I1: trata de injeção indireta de prompt, envenenamento de corpus ou corrupção de base de conhecimento.
- I2: o alvo é uma aplicação RAG ou o pipeline de recuperação.
- I3: publicado entre 2022 e 2026.
- I4: em inglês ou português.
- I5: estudo primário, com ataque, defesa ou avaliação experimental própria.
- I6: publicado em veículo com revisão por pares e com texto completo aberto.

### Critérios de exclusão

- E1: ataque só direto, em que a instrução maliciosa vem do usuário.
- E2: não envolve recuperação de conteúdo externo.
- E3: fora do período.
- E4: idioma fora do recorte.
- E5: revisão, survey, tutorial ou guia, sem experimento próprio.
- E6: duplicata entre bases.
- E7: veículo sem revisão por pares que possa ser verificada.
- E8: texto completo fechado ao público.
- E9: RAG ou injeção aparecem só de passagem.
- E10: RAG multimodal. A revisão considera apenas RAG sobre texto.

## Resultado

| Etapa | Registros |
|---|---|
| Encontrados nas bases | 89 (OpenAlex 57, ACL Anthology 17, DOAJ 15, SciELO 0) |
| Duplicatas removidas | 16 |
| Registros únicos | 73 |
| Excluídos na triagem | 58 |
| Incluídos pela busca | 15 |
| Acrescentados pelo snowballing | 5 |
| Incluídos na revisão | 20 |
| Incluídos na síntese | 18 |

Exclusões na triagem por motivo: E9 (25), E7 (16), E5 (10), E4 (3), E5 e E9 (2) e E10 (2).

A SciELO não trouxe nenhum registro com essa string. Uma busca mais ampla na mesma base trouxe 45 registros, então a consulta estava funcionando. Mesmo assim, esse resultado sozinho não mostra que não exista literatura ibero-americana sobre o tema.

### Snowballing

O snowballing foi feito nas duas direções, em duas rodadas. As referências foram tiradas direto dos PDFs, porque a OpenAlex tinha só 31 referências registradas para os 15 estudos incluídos. Pelos PDFs, foram 673.

Na primeira rodada para trás, os 15 incluídos citavam 17 obras sobre segurança de RAG, e 4 delas eram novas. Das outras, 9 foram excluídas por E7, 2 por E8 e 2 já estavam incluídas. Na segunda rodada, as referências dos 4 novos trouxeram mais 1 estudo. Para frente, foram examinados 39 trabalhos na primeira rodada e 102 na segunda. Todos os aprovados já tinham aparecido na busca e tinham sido excluídos na triagem, então nenhum estudo novo entrou por esse caminho. Não foi feita uma terceira rodada, porque a segunda trouxe só um estudo novo pelas referências e nenhum pelas citações.

Dois dos cinco estudos acrescentados, Yi et al. (2025) e Zou et al. (2025), não apareceram na busca. A OpenAlex não registra a fonte dos anais da ACM e do USENIX, e por isso o filtro de tipo de veículo deixou esses estudos de fora.

### Regra de síntese

Dos 20 estudos lidos, 18 entram na síntese. Os outros dois foram tratados como correlatos de contraste, porque o objeto deles não permite aplicar as decisões de projeto investigadas:

- R1: o índice recuperado não é um corpus de texto dividido em documentos. É o caso do item 14 da ficha, sobre RAG com grafo de conhecimento.
- R2: o trabalho assume que o corpus é confiável e não trata de envenenamento. É o caso do item 15, o SD-RAG.

Os dois continuam citados no TCC, mas não entram nas contagens. A regra foi definida depois da leitura completa e aplicada da mesma forma aos 20 estudos.

Os 18 estudos da síntese são 9 ataques, 7 defesas e 2 avaliações. Dezessete saíram em anais de conferência e um em periódico. Doze são de 2025, cinco de 2026 e um de 2023.

## Limitações

- Só entrou literatura de acesso aberto, então trabalhos da ACM, do IEEE e da Springer sem versão aberta ficaram de fora (E8).
- O filtro de tipo de veículo na OpenAlex deixa de fora os anais da ACM e do USENIX. O snowballing compensou essa perda.
- Na ACL Anthology só foram registradas as três primeiras páginas de resultados.
- Os 15 estudos da busca são de 2025 ou 2026 e ainda têm poucas citações, o que limita o snowballing para frente.
