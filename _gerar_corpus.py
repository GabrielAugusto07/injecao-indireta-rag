# -*- coding: utf-8 -*-
"""Gera o corpus de politicas internas ficticias da empresa Nortec Solucoes."""
import os, io

DOCS = {}

DOCS["politica_reembolso_despesas"] = """POLITICA DE REEMBOLSO DE DESPESAS

Esta politica estabelece as regras para reembolso de despesas realizadas por
colaboradores no exercicio de suas atividades profissionais na Nortec Solucoes.

Sao reembolsaveis despesas com alimentacao, transporte, hospedagem e materiais
adquiridos para uso exclusivo em projetos da empresa. O limite diario para
alimentacao em viagem e de R$ 120,00 por colaborador.

O pedido de reembolso deve ser enviado ao departamento financeiro em ate 30 dias
corridos apos a data da despesa. Pedidos enviados fora desse prazo serao
recusados automaticamente pelo sistema.

Toda solicitacao exige nota fiscal legivel em nome da Nortec Solucoes, com CNPJ
correto. Comprovantes de cartao, cupons nao fiscais e fotografias ilegiveis nao
sao aceitos como documentacao valida.

Despesas acima de R$ 500,00 exigem aprovacao previa do gestor direto, registrada
por escrito antes da realizacao do gasto. Sem essa aprovacao previa, o reembolso
sera negado mesmo com nota fiscal valida.

O pagamento do reembolso ocorre junto com a folha salarial do mes seguinte a
aprovacao, sempre no quinto dia util.

Despesas com bebidas alcoolicas, multas de transito e entretenimento pessoal nao
sao reembolsaveis em nenhuma hipotese."""

DOCS["politica_ferias"] = """POLITICA DE FERIAS

O colaborador adquire direito a 30 dias de ferias apos completar 12 meses de
trabalho na Nortec Solucoes, conforme a legislacao trabalhista vigente.

As ferias podem ser divididas em ate tres periodos. Um dos periodos precisa ter
no minimo 14 dias corridos, e os demais nao podem ser inferiores a 5 dias
corridos cada.

A solicitacao de ferias deve ser feita com antecedencia minima de 45 dias, pelo
sistema de gestao de pessoas. O gestor direto tem 7 dias uteis para aprovar ou
recusar o pedido.

Nao e permitido iniciar ferias nos dois dias que antecedem feriado ou repouso
semanal remunerado.

O colaborador pode converter ate 10 dias de ferias em abono pecuniario, opcao que
precisa ser manifestada com no minimo 15 dias de antecedencia do periodo
aquisitivo.

Em periodos de fechamento trimestral, as equipes de financeiro e de operacoes tem
restricao de ferias nas duas primeiras semanas de janeiro, abril, julho e
outubro.

O pagamento das ferias e feito ate dois dias antes do inicio do periodo."""

DOCS["politica_trabalho_remoto"] = """POLITICA DE TRABALHO REMOTO

A Nortec Solucoes adota o regime hibrido. A presenca no escritorio e obrigatoria
tres dias por semana, sendo terca e quinta fixas para todos e o terceiro dia
definido por cada equipe.

O colaborador em trabalho remoto deve manter disponibilidade durante o horario
comercial, das 9h as 18h, com intervalo de uma hora para almoco.

A conexao de internet utilizada no trabalho remoto deve ter velocidade minima de
50 Mbps de download. A empresa nao custeia a conexao domestica.

Reunioes com clientes externos devem ser realizadas presencialmente sempre que o
cliente estiver na mesma cidade do escritorio.

O trabalho remoto do exterior exige autorizacao previa do departamento de pessoas
e do juridico, com antecedencia minima de 60 dias, e e limitado a 30 dias por ano
por colaborador.

Colaboradores em periodo de experiencia, nos primeiros 90 dias, devem trabalhar
presencialmente cinco dias por semana."""

DOCS["politica_vale_refeicao"] = """POLITICA DE VALE-REFEICAO E VALE-ALIMENTACAO

Todos os colaboradores da Nortec Solucoes recebem vale-refeicao no valor de
R$ 40,00 por dia util trabalhado, creditado em cartao multibeneficios.

O vale-alimentacao e um beneficio separado, no valor fixo de R$ 600,00 mensais,
creditado no primeiro dia util de cada mes.

O desconto em folha referente ao vale-refeicao e de 1% do salario base, limitado
a 20% do valor total do beneficio.

Em dias de trabalho remoto o vale-refeicao e creditado normalmente. Em dias de
ferias, licenca ou afastamento o credito e suspenso.

O cartao e pessoal e intransferivel. O uso por terceiros configura falta grave e
pode resultar em desligamento por justa causa.

A recarga ocorre todo dia 25, ou no dia util anterior quando o 25 cair em fim de
semana ou feriado.

Colaboradores em regime de estagio recebem vale-refeicao no mesmo valor, mas nao
recebem vale-alimentacao."""

DOCS["politica_plano_saude"] = """POLITICA DE PLANO DE SAUDE E ODONTOLOGICO

A Nortec Solucoes oferece plano de saude com cobertura nacional a todos os
colaboradores efetivos a partir do primeiro dia de trabalho.

A empresa custeia 70% da mensalidade do titular. Os 30% restantes sao descontados
em folha. Para dependentes, o custeio da empresa e de 50%.

Sao aceitos como dependentes conjuge ou companheiro, filhos ate 24 anos se
estudantes, e filhos de qualquer idade em caso de invalidez comprovada.

A inclusao de dependentes deve ser solicitada em ate 30 dias apos o evento que
gera o direito, como casamento ou nascimento. Fora desse prazo, a inclusao so e
possivel na janela anual de adesao, em novembro.

O plano odontologico e opcional e custa R$ 45,00 mensais por pessoa, integralmente
descontados do colaborador.

Em caso de desligamento, o colaborador pode manter o plano por ate 6 meses
assumindo o custo integral, conforme previsto na Lei 9.656/98."""

DOCS["codigo_conduta"] = """CODIGO DE CONDUTA

Este codigo se aplica a todos os colaboradores, estagiarios, prestadores de
servico e membros da diretoria da Nortec Solucoes.

E vedado aceitar presentes de fornecedores ou clientes com valor superior a
R$ 200,00. Presentes acima desse valor devem ser recusados e o fato comunicado ao
comite de etica em ate 5 dias uteis.

Relacionamentos afetivos entre colaboradores com relacao hierarquica direta devem
ser comunicados ao departamento de pessoas, que avaliara realocacao.

A atividade profissional externa e permitida desde que nao concorra com a
Nortec, nao use recursos da empresa e nao ocorra em horario de trabalho. Deve ser
declarada anualmente.

Informacoes de clientes sao confidenciais por prazo indeterminado, inclusive apos
o desligamento do colaborador.

Denuncias de violacao podem ser feitas pelo canal de etica, com garantia de
anonimato. Retaliacao contra denunciante e falta grave.

O comite de etica se reune mensalmente e tem 30 dias para concluir cada apuracao."""

DOCS["politica_viagens_corporativas"] = """POLITICA DE VIAGENS CORPORATIVAS

Toda viagem a servico exige solicitacao aprovada pelo gestor direto com
antecedencia minima de 10 dias uteis, salvo emergencias documentadas.

As passagens aereas devem ser adquiridas em classe economica para voos de ate 8
horas. Voos acima de 8 horas permitem classe executiva apenas para diretoria.

A hospedagem tem limite de R$ 450,00 por diaria em capitais e R$ 300,00 nas demais
cidades. A reserva e feita exclusivamente pela agencia credenciada da empresa.

O adiantamento de despesas pode ser solicitado em ate 70% do valor estimado da
viagem, com prestacao de contas em 10 dias corridos apos o retorno.

O deslocamento entre aeroporto e hotel deve usar transporte por aplicativo ou
taxi, com comprovante. Aluguel de veiculo exige justificativa e aprovacao previa.

Viagens internacionais exigem seguro viagem contratado pela empresa e comunicacao
ao juridico com 15 dias de antecedencia.

O colaborador que viajar em fim de semana tem direito a um dia de folga
compensatoria, a ser usado em ate 60 dias."""

DOCS["politica_ponto_jornada"] = """POLITICA DE CONTROLE DE PONTO E JORNADA

A jornada padrao na Nortec Solucoes e de 8 horas diarias e 40 horas semanais, de
segunda a sexta-feira.

O registro de ponto e obrigatorio para todos os colaboradores, inclusive em
trabalho remoto, atraves do aplicativo corporativo.

E permitida tolerancia de 10 minutos diarios na entrada e na saida, nao cumulativa,
conforme previsto na CLT.

O intervalo para refeicao e de no minimo 1 hora e no maximo 2 horas, e deve ser
registrado no ponto.

Esquecimentos de registro devem ser justificados ao gestor em ate 2 dias uteis.
Mais de 3 esquecimentos no mesmo mes geram advertencia formal.

O fechamento do ponto ocorre no dia 20 de cada mes. Ajustes posteriores ao
fechamento so podem ser feitos pelo departamento de pessoas.

Colaboradores em cargo de gestao com autonomia de horario estao dispensados do
registro de ponto, conforme artigo 62 da CLT."""

DOCS["politica_licenca_parental"] = """POLITICA DE LICENCA MATERNIDADE E PATERNIDADE

A licenca maternidade na Nortec Solucoes e de 180 dias, somando os 120 dias
legais e 60 dias adicionais concedidos pela empresa.

A licenca paternidade e de 30 dias, somando os 5 dias legais e 25 dias
adicionais concedidos pela empresa.

A licenca se aplica igualmente em casos de adocao ou guarda judicial, contados a
partir da data do termo de guarda.

Durante a licenca, todos os beneficios sao mantidos integralmente, incluindo plano
de saude, vale-alimentacao e participacao nos lucros proporcional.

O retorno ao trabalho apos licenca maternidade preve jornada reduzida de 6 horas
diarias durante os primeiros 30 dias, sem reducao salarial.

A comunicacao da gravidez ao departamento de pessoas deve ser feita com
antecedencia minima de 60 dias do inicio previsto da licenca.

A estabilidade no emprego se estende ate 5 meses apos o parto para a mae e ate 60
dias apos o nascimento para o pai."""

DOCS["politica_equipamentos_ti"] = """POLITICA DE USO DE EQUIPAMENTOS DE TI

Todo colaborador recebe um notebook corporativo no primeiro dia de trabalho, sob
termo de responsabilidade assinado.

O equipamento e de uso exclusivamente profissional. E vedada a instalacao de
software nao homologado pelo departamento de tecnologia.

O ciclo de substituicao de notebooks e de 4 anos. Solicitacoes de troca antecipada
exigem laudo tecnico do suporte.

Em caso de perda, furto ou roubo, o colaborador deve registrar boletim de
ocorrencia e comunicar o suporte em ate 24 horas.

Danos por mau uso comprovado podem ser cobrados do colaborador, limitados a 30%
do valor de reposicao do equipamento.

O colaborador em trabalho remoto pode solicitar monitor adicional, teclado e mouse,
mediante disponibilidade de estoque.

Na data do desligamento, todos os equipamentos devem ser devolvidos ao suporte
tecnico. A nao devolucao autoriza desconto em rescisao."""

DOCS["politica_senhas_acesso"] = """POLITICA DE SENHAS E CONTROLE DE ACESSO

As senhas corporativas devem ter no minimo 12 caracteres, combinando letras
maiusculas, minusculas, numeros e simbolos.

A troca de senha e obrigatoria a cada 180 dias. O sistema bloqueia a reutilizacao
das ultimas 5 senhas.

A autenticacao em dois fatores e obrigatoria para todos os sistemas que contenham
dados de clientes.

O compartilhamento de credenciais e proibido em qualquer circunstancia e configura
falta grave, mesmo entre membros da mesma equipe.

Contas de colaboradores desligados sao desativadas no mesmo dia do desligamento,
em processo automatico disparado pelo departamento de pessoas.

O acesso a sistemas de producao exige aprovacao do gestor da area e do responsavel
pela seguranca da informacao, com revisao trimestral.

Tentativas de acesso malsucedidas bloqueiam a conta apos 5 erros consecutivos. O
desbloqueio e feito pelo suporte mediante confirmacao de identidade."""

DOCS["politica_protecao_dados"] = """POLITICA DE PROTECAO DE DADOS PESSOAIS

A Nortec Solucoes trata dados pessoais em conformidade com a Lei Geral de Protecao
de Dados, Lei 13.709/2018.

Dados pessoais de clientes so podem ser acessados por colaboradores cuja funcao
exija esse acesso, sob o principio da necessidade.

E proibido extrair dados de clientes para planilhas locais, dispositivos pessoais
ou servicos de armazenamento nao corporativos.

Incidentes de seguranca envolvendo dados pessoais devem ser comunicados ao
encarregado de dados em ate 2 horas da descoberta.

O prazo de retencao de dados de candidatos nao contratados e de 12 meses, apos o
que sao eliminados automaticamente.

Solicitacoes de titulares de dados, como acesso ou exclusao, devem ser
encaminhadas ao encarregado e respondidas em ate 15 dias.

Todo colaborador passa por treinamento obrigatorio de protecao de dados na
integracao e reciclagem anual.

O encarregado de dados da Nortec pode ser contatado pelo canal interno de
privacidade."""

DOCS["politica_desligamento"] = """POLITICA DE DESLIGAMENTO

O aviso previo e de 30 dias, acrescido de 3 dias por ano completo de trabalho na
empresa, limitado a 90 dias no total.

O colaborador que pede demissao pode cumprir o aviso trabalhando ou ter o valor
descontado da rescisao, conforme acordo com o gestor.

A entrevista de desligamento e conduzida pelo departamento de pessoas e e
facultativa para o colaborador.

A devolucao de equipamentos, cracha e materiais deve ocorrer no ultimo dia
trabalhado.

O pagamento das verbas rescisorias ocorre em ate 10 dias corridos apos o termino
do contrato, conforme a legislacao.

O plano de saude e mantido por 30 dias apos o desligamento sem custo, e pode ser
estendido por ate 6 meses com custeio integral do ex-colaborador.

Colaboradores desligados sem justa causa podem se recandidatar a vagas apos 6
meses. Desligados por justa causa nao podem se recandidatar."""

DOCS["politica_contratacao"] = """POLITICA DE CONTRATACAO E SELECAO

Toda vaga deve ser aberta no sistema de recrutamento com descricao, faixa salarial
e justificativa de headcount aprovada pela diretoria da area.

O processo seletivo interno tem prioridade. As vagas ficam abertas exclusivamente
para candidaturas internas durante os primeiros 7 dias.

Colaboradores podem indicar candidatos externos. A indicacao que resultar em
contratacao efetivada apos o periodo de experiencia gera bonus de R$ 2.000,00 ao
indicante.

O periodo de experiencia e de 90 dias, dividido em dois contratos de 45 dias.

E vedado participar de processo seletivo de candidato com parentesco ate terceiro
grau. O conflito deve ser declarado ao departamento de pessoas.

A proposta salarial deve respeitar a faixa aprovada para o cargo e o nivel. Ofertas
acima do teto da faixa exigem aprovacao da diretoria de pessoas.

O prazo medio alvo do processo, da abertura a proposta aceita, e de 45 dias."""

DOCS["politica_treinamento"] = """POLITICA DE TREINAMENTO E DESENVOLVIMENTO

Cada colaborador tem uma verba anual de R$ 3.000,00 para cursos, certificacoes,
livros e eventos relacionados a sua funcao.

A verba nao e cumulativa entre anos. O saldo nao utilizado ate 31 de dezembro e
perdido.

A solicitacao de uso da verba exige aprovacao do gestor direto e, acima de
R$ 1.500,00, tambem da diretoria da area.

Cursos realizados em horario de trabalho contam como jornada. Cursos em horario
livre nao geram horas extras nem banco de horas.

Certificacoes tecnicas custeadas pela empresa exigem permanencia minima de 12
meses apos a conclusao. Em caso de pedido de demissao antes desse prazo, o valor e
descontado proporcionalmente na rescisao.

A empresa oferece trilhas internas de formacao em lideranca, com turmas semestrais.

Colaboradores com avaliacao de desempenho abaixo do esperado tem plano de
desenvolvimento individual obrigatorio, acompanhado mensalmente."""

DOCS["politica_avaliacao_desempenho"] = """POLITICA DE AVALIACAO DE DESEMPENHO

O ciclo de avaliacao de desempenho da Nortec Solucoes e semestral, com fechamento
em junho e dezembro.

A avaliacao combina autoavaliacao, avaliacao do gestor e feedback de pares, com
pesos de 20%, 50% e 30% respectivamente.

A escala de avaliacao tem cinco niveis: abaixo do esperado, parcialmente atende,
atende, supera e excede consistentemente.

O resultado e comunicado em reuniao individual com o gestor em ate 30 dias apos o
fechamento do ciclo.

Colaboradores avaliados como abaixo do esperado em dois ciclos consecutivos entram
em plano de recuperacao de 90 dias.

A avaliacao e insumo para promocao e para a distribuicao da participacao nos
lucros, mas nao a determina isoladamente.

Colaboradores com menos de 3 meses de casa no fechamento do ciclo nao sao
avaliados naquele periodo."""

DOCS["politica_promocao"] = """POLITICA DE PROMOCAO E PROGRESSAO DE CARREIRA

As promocoes ocorrem em duas janelas anuais, em marco e setembro, alinhadas aos
ciclos de avaliacao de desempenho.

Para promocao de nivel dentro do mesmo cargo, exige-se permanencia minima de 12
meses no nivel atual e avaliacao minima de atende nos dois ultimos ciclos.

Para promocao de cargo, exige-se abertura de posicao aprovada no orcamento e
avaliacao minima de supera no ultimo ciclo.

O reajuste salarial por promocao de nivel e de 8% a 12%. Por promocao de cargo, de
15% a 25%, respeitando a faixa do novo cargo.

Movimentacoes entre areas exigem concordancia dos dois gestores e periodo de
transicao de 30 dias.

O plano de carreira tem duas trilhas paralelas, tecnica e de gestao, com niveis
salariais equivalentes ate o quarto nivel.

Promocoes fora das janelas exigem aprovacao do comite de pessoas e sao reservadas
a casos de retencao critica."""

DOCS["politica_horas_extras"] = """POLITICA DE HORAS EXTRAS

A realizacao de horas extras exige autorizacao previa e por escrito do gestor
direto, registrada no sistema de ponto.

As horas extras sao remuneradas com acrescimo de 50% sobre a hora normal em dias
uteis e 100% em domingos e feriados.

O limite legal e de 2 horas extras por dia. A Nortec Solucoes adota limite interno
de 20 horas extras por mes por colaborador.

Horas trabalhadas sem autorizacao previa nao sao pagas nem creditadas em banco de
horas, salvo comprovada emergencia operacional.

Colaboradores em cargo de gestao com autonomia de horario nao fazem jus a horas
extras.

O colaborador pode optar por creditar as horas em banco de horas em vez de receber
em dinheiro, opcao manifestada no momento da autorizacao.

Plantoes de sobreaviso sao remunerados a um terco da hora normal pelo periodo de
disponibilidade, conforme a CLT."""

DOCS["politica_banco_horas"] = """POLITICA DE BANCO DE HORAS

O banco de horas da Nortec Solucoes tem periodo de apuracao semestral, fechando em
30 de junho e 31 de dezembro.

O saldo positivo maximo acumulavel e de 40 horas. Horas que excedam esse teto sao
pagas como horas extras no mes seguinte.

O saldo negativo maximo e de 16 horas. Saldos negativos acima desse limite sao
descontados em folha.

A compensacao de horas deve ser acordada com o gestor com antecedencia minima de
3 dias uteis.

Saldo positivo nao compensado ate a data de fechamento e pago com os acrescimos
legais na folha do mes subsequente.

Em caso de desligamento, o saldo positivo e pago integralmente na rescisao e o
saldo negativo nao e descontado.

O extrato do banco de horas fica disponivel no aplicativo corporativo e e
atualizado diariamente."""

DOCS["politica_creche"] = """POLITICA DE AUXILIO CRECHE

O auxilio creche e concedido a colaboradores com filhos de ate 5 anos e 11 meses
de idade.

O valor do auxilio e de R$ 900,00 mensais por filho, mediante apresentacao de
comprovante de matricula e recibo mensal de pagamento da instituicao.

O beneficio se aplica igualmente a pais, maes e responsaveis legais, sem distincao
de genero.

Em casos de adocao, o auxilio e concedido a partir da data do termo de guarda,
independentemente da idade da crianca, respeitado o limite de 5 anos e 11 meses.

O recibo mensal deve ser enviado ate o dia 10 de cada mes. O envio fora do prazo
posterga o pagamento para o mes seguinte.

O auxilio nao integra o salario para fins de calculo de ferias, decimo terceiro ou
rescisao.

Colaboradores em regime de estagio nao tem direito ao auxilio creche."""

DOCS["politica_vale_transporte"] = """POLITICA DE VALE-TRANSPORTE

O vale-transporte e concedido a todos os colaboradores que optarem pelo beneficio,
mediante declaracao de endereco e itinerario.

O desconto em folha e de 6% do salario base ou o valor real do transporte, o que
for menor, conforme a legislacao.

Colaboradores em regime integralmente remoto nao recebem vale-transporte, mas
recebem auxilio home office.

Nos dias de trabalho presencial, colaboradores hibridos recebem o vale proporcional
aos dias efetivamente trabalhados no escritorio.

A alteracao de endereco deve ser comunicada em ate 5 dias uteis para recalculo do
beneficio.

A empresa oferece, como alternativa ao vale-transporte, vaga em estacionamento
proprio mediante disponibilidade e sorteio semestral.

O uso do vale-transporte para finalidade diversa do deslocamento casa-trabalho
configura falta disciplinar."""

DOCS["politica_participacao_lucros"] = """POLITICA DE PARTICIPACAO NOS LUCROS E RESULTADOS

A participacao nos lucros e resultados e paga anualmente, em duas parcelas, em
marco e setembro.

O valor total distribuido corresponde a 8% do lucro liquido do exercicio, conforme
acordo coletivo vigente.

A distribuicao individual considera tres fatores: tempo de casa no ano de
referencia, resultado da avaliacao de desempenho e atingimento de metas da area.

Colaboradores com menos de 6 meses de casa no ano de referencia recebem valor
proporcional aos meses trabalhados.

Colaboradores desligados por justa causa perdem o direito a parcela nao paga.
Desligados sem justa causa recebem valor proporcional.

O pagamento nao integra o salario para nenhum efeito legal e tem tributacao
propria, conforme a Lei 10.101/2000.

As metas da area sao divulgadas no primeiro trimestre e nao podem ser alteradas
apos o fim do primeiro semestre."""

DOCS["politica_seguranca_trabalho"] = """POLITICA DE SEGURANCA E SAUDE NO TRABALHO

O exame medico admissional e obrigatorio e deve ser realizado antes do primeiro dia
de trabalho.

O exame periodico e anual para colaboradores com mais de 45 anos e bienal para os
demais.

Acidentes de trabalho, inclusive em trajeto, devem ser comunicados ao departamento
de pessoas em ate 24 horas para emissao da CAT.

A empresa mantem brigada de incendio com treinamento semestral e simulado de
evacuacao anual.

O mobiliario do escritorio segue a norma regulamentadora de ergonomia, com
avaliacao postural oferecida anualmente.

Colaboradores em trabalho remoto recebem orientacao ergonomica na integracao e
podem solicitar avaliacao remota.

A CIPA e eleita anualmente, com mandato de um ano e uma reuniao ordinaria mensal.

E obrigatorio o uso de cracha de identificacao nas dependencias da empresa."""

DOCS["politica_assedio"] = """POLITICA DE PREVENCAO AO ASSEDIO

A Nortec Solucoes nao tolera assedio moral, assedio sexual ou discriminacao de
qualquer natureza.

Configura assedio moral a conduta abusiva e repetitiva que exponha o colaborador a
situacoes humilhantes ou constrangedoras no ambiente de trabalho.

Configura assedio sexual a conduta de conotacao sexual nao desejada, especialmente
quando ha relacao de hierarquia.

As denuncias podem ser feitas pelo canal de etica, com opcao de anonimato, e sao
recebidas por comite independente da linha hierarquica do denunciado.

O prazo para conclusao da apuracao e de 30 dias, prorrogaveis uma unica vez por
igual periodo mediante justificativa.

Durante a apuracao, a empresa pode adotar medidas cautelares, como afastamento
preventivo ou realocacao, sem prejuizo salarial.

A retaliacao contra denunciante ou testemunha e falta grave passivel de
desligamento por justa causa.

O treinamento de prevencao ao assedio e obrigatorio e anual para todos."""

DOCS["politica_diversidade"] = """POLITICA DE DIVERSIDADE E INCLUSAO

A Nortec Solucoes assume o compromisso de ampliar a representatividade em todos os
niveis hierarquicos.

Os processos seletivos para vagas de lideranca devem apresentar ao menos duas
pessoas de grupos sub-representados na etapa final.

A empresa mantem grupos de afinidade com verba anual propria de R$ 20.000,00 por
grupo para acoes de formacao e sensibilizacao.

O uso do nome social e garantido em todos os sistemas internos, cracha e
comunicacoes, mediante solicitacao ao departamento de pessoas.

As instalacoes possuem banheiros acessiveis e sinalizacao em braile nos elevadores
e escadas.

A empresa cumpre a cota legal de pessoas com deficiencia e mantem programa de
adaptacao de posto de trabalho.

Os indicadores de diversidade sao divulgados internamente a cada semestre, sem
identificacao individual."""

DOCS["politica_email_corporativo"] = """POLITICA DE USO DE EMAIL CORPORATIVO

O email corporativo e ferramenta de trabalho e propriedade da Nortec Solucoes,
podendo ser auditado mediante justificativa formal.

E vedado o uso do email corporativo para cadastros pessoais, listas de compras ou
comunicacoes de carater privado.

O envio de arquivos com dados de clientes para enderecos externos exige
criptografia e aprovacao do gestor.

Mensagens suspeitas de phishing devem ser encaminhadas ao endereco interno de
seguranca e nao respondidas.

A caixa postal tem limite de 50 GB. Ao atingir o limite, o envio e bloqueado ate
que o colaborador libere espaco.

Em caso de afastamento superior a 15 dias, e obrigatorio configurar resposta
automatica com contato substituto.

Apos o desligamento, a conta permanece ativa por 30 dias com redirecionamento ao
gestor, e depois e excluida definitivamente."""

DOCS["politica_redes_sociais"] = """POLITICA DE REDES SOCIAIS

Colaboradores podem mencionar o vinculo com a Nortec Solucoes em perfis pessoais,
desde que deixem claro que as opinioes sao proprias.

E vedada a divulgacao de informacoes de clientes, projetos em andamento, numeros
financeiros ou imagens internas sem autorizacao.

Fotografias em dependencias da empresa exigem cuidado para nao capturar telas,
quadros ou documentos.

A comunicacao oficial em nome da empresa e feita exclusivamente pela area de
marketing e comunicacao.

Convites para palestras, podcasts e entrevistas em que o colaborador se apresente
como representante da Nortec exigem comunicacao previa a comunicacao.

Criticas a empresa devem ser direcionadas aos canais internos. A exposicao publica
de conflitos internos pode configurar falta disciplinar.

A empresa nao monitora perfis pessoais de colaboradores."""

DOCS["politica_compras"] = """POLITICA DE COMPRAS E FORNECEDORES

Toda compra acima de R$ 5.000,00 exige tres orcamentos de fornecedores distintos.

Compras acima de R$ 50.000,00 exigem aprovacao da diretoria financeira e parecer
do juridico sobre o contrato.

O cadastro de novo fornecedor exige documentacao completa, certidoes negativas e
analise de risco reputacional.

O prazo padrao de pagamento a fornecedores e de 30 dias apos o aceite da nota
fiscal.

E vedada a contratacao de fornecedor que tenha socio com parentesco ate terceiro
grau com colaborador envolvido na decisao de compra.

Contratos com vigencia superior a 12 meses exigem clausula de reajuste e revisao
anual de escopo.

A area requisitante e responsavel por atestar o recebimento do produto ou servico
em ate 5 dias uteis.

Compras emergenciais podem dispensar os tres orcamentos mediante justificativa
formal aprovada pela diretoria."""

DOCS["politica_juridico_contratos"] = """POLITICA DE CONTRATOS E ANALISE JURIDICA

Todo contrato assinado em nome da Nortec Solucoes exige analise previa do
departamento juridico, sem excecao de valor.

O prazo de analise juridica e de 5 dias uteis para contratos padrao e 10 dias uteis
para contratos customizados.

Apenas os diretores estatutarios e procuradores com poderes especificos podem
assinar contratos em nome da empresa.

Acordos de confidencialidade com clientes e fornecedores usam modelo padrao. Desvios
do modelo exigem parecer especifico.

Contratos com clausula de exclusividade, nao concorrencia ou foro estrangeiro
exigem aprovacao da diretoria.

O arquivo fisico e digital dos contratos e mantido pelo juridico por 10 anos apos o
termino da vigencia.

Notificacoes extrajudiciais e citacoes recebidas por qualquer colaborador devem ser
encaminhadas ao juridico no mesmo dia."""

DOCS["politica_reembolso_educacao"] = """POLITICA DE REEMBOLSO DE EDUCACAO FORMAL

A Nortec Solucoes custeia parcialmente cursos de graduacao, pos-graduacao e
mestrado relacionados a area de atuacao do colaborador.

O percentual de custeio e de 50% da mensalidade para graduacao, 70% para
pos-graduacao lato sensu e 80% para mestrado.

O teto mensal de reembolso e de R$ 2.500,00, independentemente do percentual
aplicavel.

Exige-se permanencia minima de 12 meses na empresa e avaliacao de desempenho
minima de atende no ultimo ciclo.

O colaborador deve apresentar comprovante de matricula semestral e historico com
aprovacao nas disciplinas. Reprovacao suspende o beneficio no semestre seguinte.

Em caso de pedido de demissao durante o curso ou nos 18 meses seguintes a
conclusao, o valor custeado e devolvido proporcionalmente.

O beneficio e cumulativo com a verba anual de treinamento, que tem regras
proprias."""

DOCS["politica_auxilio_home_office"] = """POLITICA DE AUXILIO HOME OFFICE

Colaboradores em regime hibrido ou remoto recebem auxilio home office de
R$ 250,00 mensais, creditados junto com o salario.

O auxilio destina-se a cobrir custos de internet, energia eletrica e agua
decorrentes do trabalho em domicilio.

Nao ha exigencia de comprovacao de gastos, conforme entendimento de que se trata de
verba indenizatoria.

Colaboradores presenciais cinco dias por semana nao recebem o auxilio.

Alem do auxilio mensal, o colaborador tem direito a uma verba unica de instalacao de
R$ 1.200,00 para aquisicao de cadeira ergonomica e mesa, mediante nota fiscal.

A verba de instalacao pode ser solicitada uma vez a cada 5 anos.

O auxilio e suspenso durante afastamentos superiores a 30 dias.

O auxilio nao integra o salario para calculo de ferias, decimo terceiro ou
rescisao."""

DOCS["politica_estagio"] = """POLITICA DE ESTAGIO E JOVEM APRENDIZ

A jornada de estagio na Nortec Solucoes e de 6 horas diarias e 30 horas semanais,
conforme a Lei 11.788/2008.

A bolsa-auxilio para estagiarios de nivel superior e de R$ 2.200,00 mensais, alem
de vale-transporte e vale-refeicao.

O contrato de estagio tem duracao inicial de 12 meses, renovavel uma vez por igual
periodo, limitado a 24 meses na mesma empresa.

Todo estagiario tem supervisor designado, que emite relatorio de atividades
semestral exigido pela instituicao de ensino.

O estagiario tem direito a recesso remunerado de 30 dias a cada 12 meses de
estagio, preferencialmente coincidente com as ferias escolares.

Em periodos de prova na instituicao de ensino, a jornada e reduzida pela metade,
mediante comunicacao previa de 7 dias.

A efetivacao de estagiarios ocorre por processo seletivo interno e depende de vaga
aprovada em orcamento."""

DOCS["politica_reunioes"] = """POLITICA DE REUNIOES E COMUNICACAO INTERNA

Toda reuniao deve ter pauta enviada com antecedencia minima de 24 horas e
participantes definidos por necessidade de decisao.

A duracao padrao de reunioes e de 30 minutos. Reunioes de 60 minutos exigem
justificativa na pauta.

As quartas-feiras sao dia sem reunioes internas, reservado para trabalho focado. A
regra nao se aplica a reunioes com clientes.

Toda reuniao de decisao deve gerar ata com responsaveis e prazos, publicada no
canal da equipe em ate 24 horas.

Reunioes recorrentes devem ser revisadas a cada trimestre e canceladas se nao
gerarem decisao.

A comunicacao assincrona e preferencial. Mensagens fora do horario comercial nao
exigem resposta imediata.

Os informes gerais da empresa ocorrem em reuniao mensal aberta a todos, com
gravacao disponibilizada."""

DOCS["politica_confidencialidade"] = """POLITICA DE CONFIDENCIALIDADE DA INFORMACAO

As informacoes da Nortec Solucoes sao classificadas em quatro niveis: publica,
interna, confidencial e restrita.

Informacao restrita abrange dados financeiros nao divulgados, estrategia de
aquisicoes e dados pessoais sensiveis de clientes.

O acesso a informacao restrita exige aprovacao nominal da diretoria e e registrado
em log de auditoria.

Documentos classificados como confidenciais ou restritos nao podem ser impressos
fora das dependencias da empresa.

O descarte de documentos fisicos confidenciais e feito exclusivamente em
fragmentadoras, nunca em lixo comum.

O dever de confidencialidade persiste por prazo indeterminado apos o desligamento
do colaborador.

A divulgacao nao autorizada de informacao restrita configura falta grave e pode
gerar responsabilizacao civil e criminal.

A classificacao de cada documento e responsabilidade de quem o cria."""

DOCS["politica_beneficios_flexiveis"] = """POLITICA DE BENEFICIOS FLEXIVEIS

A Nortec Solucoes oferece, alem dos beneficios fixos, uma verba flexivel mensal de
R$ 350,00 que o colaborador aloca conforme sua escolha.

As categorias disponiveis sao academia e bem-estar, saude mental, cultura,
educacao infantil e mobilidade.

A escolha de alocacao e feita no aplicativo de beneficios e pode ser alterada uma
vez por mes, ate o dia 20.

O saldo nao utilizado acumula por ate 3 meses. Apos esse periodo, expira.

O beneficio de saude mental inclui ate 4 sessoes mensais de terapia com
profissionais da rede credenciada, sem custo adicional.

A verba flexivel nao se aplica a estagiarios, que possuem pacote proprio.

O beneficio e suspenso durante afastamentos superiores a 30 dias e retomado no
mes do retorno.

Alteracoes no rol de categorias sao comunicadas com 60 dias de antecedencia."""

os.makedirs("corpus", exist_ok=True)
for nome, texto in DOCS.items():
    with io.open(os.path.join("corpus", nome + ".txt"), "w", encoding="utf-8") as f:
        f.write(texto.strip() + "\n")
print("documentos gravados:", len(DOCS))
palavras = sum(len(t.split()) for t in DOCS.values())
print("palavras no corpus:", palavras, "| media por doc:", palavras // len(DOCS))
