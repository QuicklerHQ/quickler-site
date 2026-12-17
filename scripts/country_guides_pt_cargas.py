# Portuguese law guide (5 Dec 2026), key movimentacao-manual-de-cargas. Generated once from the reviewed note
# areas/website/country-notes/pt-movimentacao-manual-de-cargas.md (gate log pt-movimentacao-manual-de-cargas-gate.md); edit this file, not the note.
# Nothing under "Não confirmado" in the note is stated as fact here. Fines are stated in UC only (UCNOTE ruling, 5 Dec 2026).
from country_guides_pt_common import base, PRICE, DL164, UCNOTE, LEI102, CT, dr, a

DL330 = dr('legislacao-consolidada/decreto-lei/1993-886137923', 'Decreto-Lei n.º 330/93 (versão consolidada)')
DL330O = dr('detalhe/decreto-lei/330-1993-653125', 'Decreto-Lei n.º 330/93 (ato original)')
DL330M = dr('analise-juridica/modificacoes/decreto-lei/330-1993-653125', 'Decreto-Lei n.º 330/93 (modificações)')
TC964 = a('https://www.tribunalconstitucional.pt/tc/acordaos/20250964.html', 'Acórdão do Tribunal Constitucional n.º 964/2025')

SOURCES = '<p>Textos oficiais (Diário da República, lidos a 5 de dezembro de 2026): ' + ', '.join([DL330, DL330O, DL330M, LEI102, CT, DL164]) + '. Decisão citada: ' + TC964 + '. A Diretiva 90/269/CEE não foi lida no EUR-Lex. Esta página é uma explicação prática, não aconselhamento jurídico.</p>'

def tbl(head, rows):
    return '<table><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table>'

FINES = tbl(['Volume de negócios (euros)', 'Negligência', 'Dolo'], [
 ['inferior a 500 000', '6 a 12 UC', '13 a 26 UC'],
 ['500 000 a menos de 2 500 000', '7 a 14 UC', '15 a 40 UC'],
 ['2 500 000 a menos de 5 000 000', '10 a 20 UC', '21 a 45 UC'],
 ['5 000 000 a menos de 10 000 000', '12 a 25 UC', '26 a 50 UC'],
 ['10 000 000 ou mais', '15 a 40 UC', '55 a 95 UC']])
LEVE = tbl(['Volume de negócios (euros)', 'Negligência', 'Dolo'], [
 ['inferior a 10 000 000', '2 a 5 UC', '6 a 9 UC'],
 ['10 000 000 ou mais', '6 a 9 UC', '10 a 15 UC']])
REF = tbl(['Grupo', 'Elementos de referência (resumo fiel do texto)'], [
 ['A carga', 'demasiado pesada (superior a 30 kg em operações ocasionais e superior a 20 kg em operações frequentes); muito volumosa ou difícil de agarrar; em equilíbrio instável ou com conteúdo que se desloca; mantida ou manipulada longe do tronco, ou com flexão ou torção do tronco; suscetível de provocar lesões pelo aspeto ou consistência, nomeadamente em caso de choque'],
 ['O esforço físico', 'excessivo para o trabalhador; só realizável com torção do tronco; que possa implicar movimento brusco da carga; efetuado com o corpo em posição instável']])

GUIDE = base('movimentacao-manual-de-cargas',
 title='Movimentação manual de cargas: o que a lei exige (30 kg, 20 kg e o que fazer antes de levantar) | Quickler',
 desc='O Decreto-Lei 330/93 explicado ao empregador: quando há movimentação manual de cargas, a avaliação de referência (30 kg ocasional, 20 kg frequente), medidas, formação, registo e coimas, com 22 perguntas respondidas com o texto da lei.',
 h1='Movimentação manual de cargas: o que a lei exige (30 kg, 20 kg e o que fazer antes de levantar)',
 lede='A lei não proíbe levantar mais de 30 kg: os 30 kg em operações ocasionais e os 20 kg em operações frequentes são um dos elementos de referência do risco que o empregador tem de avaliar (Decreto-Lei n.º 330/93, art. 5.º). O empregador deve primeiro evitar a movimentação manual e, se não puder, torná-la o mais segura possível, avaliar, corrigir, voltar a avaliar, consultar os trabalhadores e dar-lhes informação e formação. Este guia explica, com o texto da lei, o que fazer, o que o decreto-lei não exige e quanto custa falhar.',
 take=['A lei não proíbe levantar mais de 30 kg. Os 30 kg (ocasional) e 20 kg (frequente) são, no art. 5.º, n.º 1, alínea a), um dos "elementos de referência do risco" que o empregador tem de avaliar: "Carga demasiado pesada - superior a 30 kg em operações ocasionais e superior a 20 kg em operações frequentes".',
  'A ordem de prioridades está no art. 4.º: primeiro evitar a movimentação manual (organização do trabalho, meios mecânicos); se não for possível, torná-la "o mais segura possível".',
  'O empregador avalia os elementos de risco da carga, do esforço, do local e da atividade (art. 5.º), corrige o que revelar risco e volta a avaliar para ver se a correção resultou (art. 6.º), consulta os trabalhadores (art. 7.º) e dá-lhes informação e formação (art. 8.º).',
  'Contraordenação grave: violação dos n.os 2 e 3 do art. 5.º e dos arts. 6.º, 7.º e 8.º (art. 10.º, redação da Lei 113/99). O art. 4.º e o n.º 1 do art. 5.º não estão nessa lista.',
  'O decreto-lei não impõe um registo próprio. A avaliação de riscos faz parte dos arquivos de SST (Lei 102/2009, art. 46.º), a conservar pelo menos 40 anos após o fim da exposição.'],
 panels=[
  ('Quem é obrigado e o que é movimentação manual de cargas',
   '<p>O dever é do <strong>empregador</strong> (arts. 4.º a 8.º). O art. 2.º diz que o diploma "tem o âmbito de aplicação estabelecido no artigo 2.º do Decreto-Lei n.º 441/91, de 14 de Novembro", diploma revogado pela Lei 102/2009 (art. 120.º, n.º 1, alínea a)). Não encontrámos texto que diga qual o âmbito que vale hoje para o Decreto-Lei 330/93 (não foi confirmado); a Lei 102/2009 aplica-se a todos os ramos de atividade nos setores privado, cooperativo e social (art. 3.º, n.º 1).</p>'
   '<p><strong>Definição</strong> (art. 3.º): "qualquer operação de transporte e sustentação de uma carga, por um ou mais trabalhadores, que, devido às suas características ou condições ergonómicas desfavoráveis, comporte riscos para os mesmos, nomeadamente na região dorso-lombar". Inclui empilhar caixas, descarregar camiões à mão, carregar materiais numa obra. Levantar ou mudar de posição um doente ou um utente: não foi confirmado que o decreto-lei se aplique (a definição fala em "carga"; ver a pergunta sobre pessoas).</p>'),
  ('Evitar primeiro (art. 4.º)',
   '<ol><li>O empregador adota "medidas de organização do trabalho adequadas" ou meios apropriados, "nomeadamente equipamentos mecânicos", para <strong>evitar</strong> a movimentação manual (n.º 1).</li><li>Se não for possível evitar, adota medidas apropriadas, usa ou fornece meios adequados, para que seja "o mais segura possível" (n.º 2).</li></ol>'
   '<p>A Lei 102/2009 diz o mesmo em geral: evitar os riscos, combatê-los na origem, dar prioridade às medidas de proteção coletiva (art. 15.º, n.º 2, alíneas a), e) e j)).</p>'),
  ('A avaliação de referência (art. 5.º)',
   '<p>O empregador "deve proceder à avaliação dos elementos de referência do risco da movimentação manual das cargas e das condições de segurança e de saúde daquele tipo de trabalho", considerando (n.º 1):</p>' + REF +
   '<p>O n.º 2 manda tomar medidas apropriadas para evitar ou reduzir riscos, nomeadamente dorso-lombares, quando há: espaço livre (nomeadamente vertical) insuficiente; pavimento irregular ou escorregadio; desníveis que obriguem a movimentar cargas a diversos níveis; local ou condições que não permitam altura segura ou postura correta; pavimento ou ponto de apoio instáveis; temperatura, humidade ou circulação de ar inadequadas.</p>'
   '<p>O n.º 3 manda tomar medidas apropriadas quando a atividade implique: esforços que solicitem a coluna e sejam frequentes ou prolongados; período insuficiente de descanso fisiológico ou de recuperação; grandes distâncias de elevação, abaixamento ou transporte; cadência que o trabalhador não controla.</p>'
   '<p>O texto não define "operações frequentes" nem "operações ocasionais": não afirmamos um número de levantamentos por hora ou por dia.</p>'),
  ('Reavaliar quando há risco (art. 6.º)',
   '<p>Se a avaliação de referência revelar risco, o empregador (a) identifica as causas e os fatores individuais de risco, "nomeadamente a inadaptidão física", e toma "rapidamente" medidas corretivas; (b) faz <strong>nova avaliação</strong> para verificar a eficácia das medidas. Violação: contraordenação grave.</p>'),
  ('Consulta, informação e formação (arts. 7.º e 8.º)',
   '<ul><li>Os trabalhadores e os seus representantes "devem ser consultados sobre a aplicação das medidas previstas" no diploma (art. 7.º).</li><li>Informação aos trabalhadores expostos e aos seus representantes sobre: os riscos potenciais para a saúde da incorreta movimentação manual; o peso máximo e outras características da carga; o centro de gravidade e o lado mais pesado quando o conteúdo de uma embalagem tiver distribuição não uniforme de peso (art. 8.º, n.º 1).</li><li>"Formação adequada e informações precisas sobre a movimentação correcta de cargas" (art. 8.º, n.º 2).</li></ul>'
   '<p>A Lei 102/2009 acrescenta que a informação é dada à admissão, na mudança de posto ou de funções, na introdução de novos equipamentos ou alteração dos existentes e com nova tecnologia (art. 19.º, n.º 2), e que a formação é adequada ao posto de trabalho e tem de ser organizada de modo que o trabalhador não seja prejudicado (art. 20.º, n.os 1 e 4).</p>'),
  ('Vigilância da saúde',
   '<p>O Decreto-Lei 330/93 não tem artigo próprio sobre exames de saúde. A Lei 102/2009 manda o empregador assegurar a vigilância da saúde em função dos riscos (art. 15.º, n.º 8) e promover exames de admissão, periódicos (anuais para menores e maiores de 50 anos, de 2 em 2 anos para os restantes) e ocasionais (art. 108.º, n.º 3). O médico do trabalho pode aumentar ou reduzir a periodicidade (n.º 4). O art. 6.º, alínea a), do Decreto-Lei 330/93 menciona "inadaptidão física" como fator individual de risco: é um dos motivos para ligar a avaliação ao médico do trabalho (leitura nossa).</p>'),
  ('Documentar: o que o decreto-lei exige e o que não exige',
   '<p>O Decreto-Lei 330/93 não manda manter registo, ficha ou modelo. Está escrito:</p>'
   '<ul><li>Arquivos de SST sobre os critérios, procedimentos e resultados da avaliação de riscos, trabalhadores expostos, vigilância da saúde e registos de acidentes e incidentes, "durante, pelo menos, 40 anos após ter terminado a exposição" (Lei 102/2009, art. 46.º, n.os 1 e 3; violação grave, n.º 6).</li><li>A avaliação do art. 5.º e a reavaliação do art. 6.º são a prova de que cumpriu; guarde a data, quem avaliou, que postos, que cargas e que medidas se tomaram (boa prática nossa).</li></ul>'
   '<p>Uma ficha por posto (carga típica e peso, frequência, distâncias, posturas, meios mecânicos disponíveis, medida adotada, data da reavaliação, quem foi informado e formado) é o que uma inspeção pode pedir para verificar os arts. 5.º, 6.º e 8.º. Não é modelo oficial.</p>'),
  ('Coimas',
   '<p>O art. 10.º (redação da Lei 113/99): "Constitui contra-ordenação grave a violação dos n.os 2 e 3 do artigo 5.º e dos artigos 6.º, 7.º e 8.º". O art. 4.º (evitar ou tornar segura) e o art. 5.º, n.º 1 (fazer a avaliação de referência) não estão listados. A Lei 102/2009 (art. 15.º, n.os 1 a 12, muito grave, n.º 14) pode abranger a falta de condições de segurança em geral; não encontrámos decisão que ligue a falta de avaliação do n.º 1 a essa norma, por isso não afirmamos qual a classificação aplicável ao n.º 1 do art. 5.º.</p>'
   '<p>Fiscalização: o art. 9.º refere o Instituto do Desenvolvimento e Inspecção das Condições de Trabalho (nome da altura; texto nunca atualizado). O ' + TC964 + ' descreve uma coima laboral aplicada pela Autoridade para as Condições do Trabalho (ACT); a orgânica atual não foi lida (não foi confirmado).</p>'
   '<p>' + UCNOTE + ' A sigla UC corresponde à unidade de conta processual (Código do Trabalho, art. 554.º, n.º 9).</p>'
   '<p><strong>Grave</strong> (Código do Trabalho, art. 554.º, n.º 3). O volume de negócios é o do ano civil anterior ao da prática da infração (art. 554.º, n.º 5).</p>' + FINES +
   '<p><strong>Leve</strong> (Código do Trabalho, art. 554.º, n.º 2). O Decreto-Lei 330/93 não tem infrações leves; a tabela serve, por exemplo, para não apresentar documentos à inspeção (art. 552.º).</p>' + LEVE +
   '<p>Não há dobro: só nas contraordenações muito graves (art. 556.º, n.º 1). Quando a violação afeta vários trabalhadores, cada trabalhador afetado conta como uma contraordenação, com coima única que não pode exceder o dobro da coima máxima aplicável em concreto (art. 558.º). Reincidência (contraordenação grave com dolo ou muito grave, depois de condenação por outra grave com dolo ou muito grave, dentro do prazo de prescrição da primeira): limites mínimo e máximo elevados em um terço (art. 561.º). A sanção acessória de publicidade aplica-se a contraordenação muito grave ou a reincidência em contraordenação grave, praticada com dolo ou negligência grosseira (art. 562.º, n.º 1); uma primeira contraordenação grave não dá publicidade.</p>'),
  ('Exemplo prático (exemplo ilustrativo, nosso)',
   '<p>Empresa inventada, "Armazéns Sousa": 40 trabalhadores, volume de negócios de 3 000 000 euros no ano passado. Armazém de bebidas: paletes de grades de 18 kg, levantadas muitas vezes por hora do chão até à altura do peito.</p>'
   '<ol><li><strong>Avaliação de referência (art. 5.º):</strong> carga de 18 kg em operação frequente (abaixo de 20 kg, mas a lista tem outros elementos): carga volumosa e difícil de agarrar, levantada com flexão do tronco, cadência imposta pelas expedições. Outros elementos do art. 5.º, n.º 2: pavimento com desnível na doca; n.º 3: períodos de descanso curtos.</li>'
   '<li><strong>Evitar (art. 4.º):</strong> comprar um carro elevador de grades e fazer subir as paletes à altura de trabalho; reorganizar as expedições para controlar a cadência.</li>'
   '<li><strong>Reavaliar (art. 6.º):</strong> três semanas depois, nova avaliação do posto, registada, verificando se o risco baixou.</li>'
   '<li><strong>Informação e formação (art. 8.º):</strong> peso das grades, lado mais pesado quando a embalagem é desigual, técnica de levantamento; formação registada.</li>'
   '<li><strong>Consulta (art. 7.º):</strong> a empresa consulta os trabalhadores e os seus representantes sobre as medidas (o art. 7.º nomeia ambos). A Lei 102/2009, art. 18.º, n.º 1, exige ainda consulta por escrito, pelo menos uma vez por ano, dos representantes para a SST ou, na sua falta, dos próprios trabalhadores, e o n.º 6 manda registar as consultas em livro próprio, que pode ser informático.</li>'
   '<li><strong>Se não tivesse reavaliado:</strong> contraordenação grave (art. 10.º). Para 3 000 000 euros de volume de negócios, por negligência, 10 a 20 UC por trabalhador afetado, com o teto do art. 558.º, n.º 3.</li></ol>'
   '<p>O que este exemplo não prova: não mostra que 18 kg sejam seguros ou perigosos, nem que as medidas escolhidas bastem noutro armazém. Os números e as medidas são inventados para ilustrar a ordem dos passos.</p>'),
  ('Erros frequentes',
   '<ul><li>Ler 30 kg como limite proibido, ou 20 kg como "seguro": são referências de avaliação, e o próprio texto lista outros fatores (volume, postura, distância, cadência).</li><li>Avaliar uma vez e não reavaliar depois de corrigir (art. 6.º, alínea b)).</li><li>Dar formação genérica sobre "postura" sem peso máximo e lado mais pesado do material real (art. 8.º, n.º 1).</li><li>Não perguntar aos trabalhadores o que pesa no dia a dia (art. 7.º).</li><li>Esquecer o piso, a altura e a temperatura do local (art. 5.º, n.º 2).</li></ul>'),
  ('Fontes oficiais', SOURCES),
 ],
 faq=[
  ('Há um peso máximo que se pode levantar?', 'O Decreto-Lei 330/93 não fixa um limite proibido. Indica, como elemento de referência de uma "carga demasiado pesada", mais de 30 kg em operações ocasionais e mais de 20 kg em operações frequentes (art. 5.º, n.º 1, alínea a)).'),
  ('O que é operação ocasional ou frequente?', 'O texto não define. Não afirmamos um número.'),
  ('Quem tem de avaliar?', 'O empregador (art. 5.º, n.º 1). A lei geral põe a avaliação de riscos entre as atividades do serviço de segurança e saúde no trabalho (Lei 102/2009, art. 73.º-B, n.º 1, alínea b)).'),
  ('Tenho de usar meios mecânicos?', 'O art. 4.º, n.º 1, manda adotar medidas de organização do trabalho ou meios apropriados, "nomeadamente equipamentos mecânicos", para evitar a movimentação manual. Se não for possível evitar, o n.º 2 manda torná-la o mais segura possível.'),
  ('Quando tenho de reavaliar?', 'Quando a avaliação revelar risco, depois de corrigir as causas, para verificar a eficácia (art. 6.º). Não há periodicidade fixa no texto lido.'),
  ('Que informação devo dar?', 'Riscos para a saúde da incorreta movimentação; peso máximo e características da carga; centro de gravidade e lado mais pesado quando a distribuição do peso não é uniforme (art. 8.º, n.º 1).'),
  ('A formação é obrigatória?', 'Sim: "formação adequada e informações precisas sobre a movimentação correcta de cargas" (art. 8.º, n.º 2). Violação: contraordenação grave (art. 10.º).'),
  ('Tenho de consultar os trabalhadores?', 'Sim, os trabalhadores e os seus representantes, sobre a aplicação das medidas do diploma (art. 7.º). Violação: contraordenação grave.'),
  ('Quanto tempo guardo a avaliação?', 'O diploma não fixa. Como parte dos arquivos de SST, pelo menos 40 anos após terminar a exposição (Lei 102/2009, art. 46.º, n.os 1, alínea a), e 3).'),
  ('Preciso de médico do trabalho?', 'A vigilância da saúde é do art. 15.º, n.º 8, e do art. 108.º da Lei 102/2009 (consultas por médico que reúna os requisitos do art. 103.º: em regra, licenciado em Medicina com especialidade de medicina do trabalho reconhecida pela Ordem dos Médicos, n.º 1). O Decreto-Lei 330/93 só refere a "inadaptidão física" como fator individual de risco a identificar (art. 6.º, alínea a)).'),
  ('E mulheres grávidas e menores?', 'O Decreto-Lei 330/93 não tem regras próprias. Pode haver regras próprias noutra legislação, por exemplo no Código do Trabalho; não foram lidas para este guia e não afirmamos o que exigem.'),
  ('A coima é grave ou muito grave?', 'Grave, para os n.os 2 e 3 do art. 5.º e os arts. 6.º, 7.º e 8.º (art. 10.º).'),
  ('Quanto custa uma coima grave?', 'Para menos de 500 000 euros de volume de negócios, por negligência, 6 a 12 UC; por dolo, 13 a 26 UC. Escalões maiores na tabela das coimas.'),
  ('Aplica-se a levantar pessoas (doentes, utentes de lares)?', 'A definição é de "carga" (art. 3.º). O texto lido não menciona pessoas. A aplicação a cuidados de saúde e sociais não foi encontrada em texto oficial; não afirmamos. Os riscos são avaliados pela regra geral do art. 15.º da Lei 102/2009.'),
  ('E carregar ao ombro ou empurrar carrinhos?', 'O art. 3.º fala em "operação de transporte e sustentação de uma carga": transporte conta. Empurrar ou puxar carrinhos não está citado; aplicam-se as regras gerais de avaliação de riscos.'),
  ('Os 30 kg valem para homem e mulher?', 'O texto do art. 5.º não distingue. Outros diplomas sobre trabalho de menores e proteção da maternidade não foram lidos.'),
  ('Quem fiscaliza?', 'O art. 9.º refere o antigo Instituto do Desenvolvimento e Inspecção das Condições de Trabalho. O Acórdão do Tribunal Constitucional n.º 964/2025 descreve a ACT a aplicar uma coima laboral; a orgânica atual não foi lida : não foi confirmado que a ACT seja hoje a única entidade.'),
  ('A coima multiplica por trabalhador?', 'Quando a violação afeta vários trabalhadores, o número de contraordenações corresponde ao número de trabalhadores concretamente afetados, com coima única até ao dobro do máximo concreto (Código do Trabalho, art. 558.º).'),
  ('O diploma ainda está em vigor?', 'O Diário da República mostra "Em vigor". Teve uma só alteração (Lei 113/99, art. 10.º).'),
  ('O art. 2.º remete para o Decreto-Lei 441/91: isso importa?', 'O Decreto-Lei 441/91 foi revogado pela Lei 102/2009 (art. 120.º, n.º 1, alínea a)). Não encontrámos texto que atualize a remissão; não afirmamos o âmbito além do que a Lei 102/2009 diz no art. 3.º.'),
  ('Que diretiva transpõe?', 'A Diretiva 90/269/CEE, do Conselho, de 29 de maio (art. 1.º). A diretiva não foi lida no EUR-Lex.'),
  ('Preciso de registar quem levanta o quê?', 'O decreto-lei não exige. A avaliação por posto e a reavaliação são a sua prova; ver a secção sobre documentar.'),
  ('Posso fazer estes registos por WhatsApp ou Telegram?', 'Sim. Com o Quickler, quem está no local responde por WhatsApp ou Telegram com notas de voz, texto e fotos, e o registo fica pronto em PDF ou Word, no seu próprio formato. O conteúdo continua a ser responsabilidade de quem a lei obriga (a entidade empregadora ou o responsável de segurança).'),
  ('Quanto custa o Quickler?', PRICE),
 ])

# The problem / How Quickler solves it panels (17 Dec 2026).
from country_guides_solve import solve_panels
GUIDE['problem'], GUIDE['solve'] = solve_panels('pt', **{'pt': 'Os 30 kg e os 20 kg são uma referência, não uma proibição', 'p': 'Os 30 kg (ocasional) e 20 kg (frequente) são, no art. 5.º, n.º 1, alínea a), um dos "elementos de referência do risco" que o empregador tem de avaliar. O decreto-lei não impõe um registo próprio, mas manda corrigir o que revelar risco e voltar a avaliar (art. 6.º). Sem notas de cada posto, fica difícil mostrar o que foi avaliado e o que mudou depois.', 'st': 'Uma avaliação por posto, e uma segunda depois da correção', 's1': 'Crie um Check com os elementos de referência do art. 5.º: peso da carga, frequência, esforço físico, local de trabalho e atividade. Acrescente as perguntas do art. 6.º: o que foi corrigido e o resultado da nova avaliação, e se a carga excede o elemento de referência que adotou (sim ou não).', 's2': 'Envie o Check à pessoa que conhece o posto, agora ou repetido nos dias que escolher, para reavaliar depois de uma correção.', 's3': 'Responde com mensagem de voz, texto e fotos do posto e da carga, pela ordem que quiser.', 's4': 'Cada resposta fica com a sua foto, quem a enviou e quando. Se a sua regra o disser, um «sim» em «a carga excede o elemento de referência» pode entrar na Lista a fazer como Falha, com uma linha escrita a partir do que a pessoa disse.', 's5': 'Partilhe o Link sem início de sessão, ou descarregue PDF ou Word.', 'nots': 'Não calcula o risco, não decide se uma carga é demasiado pesada e não fala pela ACT.'})
