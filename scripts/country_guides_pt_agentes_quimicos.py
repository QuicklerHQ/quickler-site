# Portuguese law guide (5 Dec 2026), key agentes_quimicos. Generated once from the reviewed note
# areas/website/country-notes/pt-agentes-quimicos-dl-24-2012.md (gate log pt-agentes-quimicos-dl-24-2012-gate.md); edit this file, not the note.
# Nothing under "Não confirmado" in the note is stated as fact here.
from country_guides_pt_common import base, PRICE, DL164, UCNOTE, CT, dr, a

DL24 = dr('legislacao-consolidada/decreto-lei/2012-115495237', 'Decreto-Lei n.º 24/2012 (versão consolidada)')
DL203 = dr('detalhe/decreto-lei/203-2026-1184326799', 'Decreto-Lei n.º 203/2026')

def tbl(head, rows):
    return '<table><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table>'

SOURCES = '<p>Textos oficiais (Diário da República, lidos a 5 de dezembro de 2026): ' + ', '.join([DL24, DL203, CT, DL164]) + '. Os anexos III e IV do Decreto-Lei n.º 24/2012 não foram lidos. Esta página é uma explicação prática, não aconselhamento jurídico.</p>'

P_APLICA = ('<p>O diploma aplica-se a "todas as actividades dos sectores privado, cooperativo e social, da administração pública central, regional e local, dos institutos públicos e das demais pessoas colectivas de direito público, bem como a trabalhadores por conta própria", e ao transporte de mercadorias perigosas, sem prejuízo de legislação especial (art. 2.º n.º 1). Não prejudica as disposições especiais sobre agentes cancerígenos, mutagénicos ou tóxicos para a reprodução (art. 2.º n.º 2 alínea a)).</p>'
 '<p>Definição que importa: "agente químico perigoso" inclui os agentes que cumprem os critérios de perigo do Regulamento (CE) 1272/2008, estejam ou não classificados, e os que, mesmo sem esses critérios, possam apresentar riscos devido às suas propriedades físico-químicas, químicas ou toxicológicas e à forma como são usados ou estão presentes no local de trabalho, incluindo qualquer agente sujeito a um valor-limite de exposição profissional fixado no diploma (art. 3.º alínea c) subalíneas i) e ii)).</p>'
 '<p>Exemplo ilustrativo, nosso: um produto de limpeza, uma tinta, uma cola ou um solvente fica abrangido se cumprir esta definição. A lei não traz uma lista de produtos; cada empregador verifica os seus.</p>')

P_AVAL = ('<p>O que a lei manda ter em conta, "nomeadamente" (lista aberta, art. 7.º n.º 2): as propriedades perigosas; as informações das fichas de dados de segurança (REACH) e a avaliação específica de riscos fornecida pelo fabricante; a natureza, o grau e a duração da exposição; a presença simultânea de vários agentes; as condições de trabalho e a quantidade; os valores-limite dos anexos I e III; os valores-limite de agentes cancerígenos, mutagénicos, tóxicos para a reprodução e amianto fixados em legislação especial; o efeito das medidas de prevenção; os resultados da vigilância da saúde.</p>'
 '<p>Regras de registo e atualização:</p>'
 + tbl(['Regra', 'Texto da lei', 'Artigo'], [
  ['Registo', '"registada e devidamente justificada em suporte de papel ou digital"', 'art. 7.º n.º 3'],
  ['Avaliação simplificada', 'pode conter "uma justificação do empregador" se a natureza e a dimensão dos riscos não justificarem avaliação mais pormenorizada', 'art. 7.º n.º 4'],
  ['Atualização', 'alterações significativas; valor-limite obrigatório ou biológico ultrapassado; resultado da vigilância da saúde', 'art. 7.º n.º 5'],
  ['Manutenção e outras tarefas', 'incluem-se "todas as actividades específicas, nomeadamente a manutenção", com exposição significativa previsível', 'art. 7.º n.º 6'],
  ['Início da atividade', 'só "após avaliação de riscos e execução das medidas preventivas adequadas"', 'art. 7.º n.º 7']])
 + '<p>Quando o resultado da avaliação revela risco, aplicam-se as medidas dos arts. 9.º a 15.º, "salvo se o resultado demonstrar que a quantidade do agente químico perigoso existente no local de trabalho constitui um baixo risco e que as medidas adoptadas nos termos do n.º 1 do artigo seguinte são suficientes para o reduzir" (art. 8.º).</p>')

P_MEDIDAS = ('<ul>'
 '<li>Medidas gerais: métodos de trabalho adequados, equipamento adequado, manutenção segura, reduzir ao mínimo o número de expostos, a duração e o grau de exposição, higienização e a quantidade de agente usada (art. 9.º n.º 1).</li>'
 '<li>Medidas específicas: quando não for possível eliminar ou reduzir ao mínimo, o empregador substitui o agente ou processo por outro sem perigo ou com menor perigo ou, se a substituição não for possível, usa "outra medida preventiva de eficácia equivalente" (art. 10.º n.º 1). Onde a substituição não elimina os riscos, aplica proteção por esta ordem: controlos técnicos e equipamentos, proteção coletiva na fonte (por exemplo ventilação), e só por fim proteção individual, "incluindo a utilização de equipamentos de protecção individual, se não for possível evitar a exposição por outros meios" (art. 10.º n.º 2).</li>'
 '<li>Medidas técnicas ou organizativas: armazenagem, manuseamento e separação de agentes incompatíveis (art. 11.º n.º 1); se a natureza do trabalho não o permitir, evitar fontes de ignição e atenuar os efeitos de incêndio ou explosão (n.º 2); e ainda, entre outros pontos, controlo adequado das instalações e equipamentos e redução ao mínimo da emissão de poeiras e fumos (n.º 3).</li></ul>')

P_EMERG = '<p>O empregador "deve dispor de um plano de acção com as medidas adequadas em situação de acidente, incidente ou de emergência resultante da presença de agentes químicos perigosos no local de trabalho" (n.º 1). O plano "deve prever a realização periódica de exercícios de segurança e a disponibilização dos meios adequados de primeiros socorros" (n.º 2). O texto lido não fixa a periodicidade dos exercícios.</p>'

P_MEDICAO = '<p>O empregador mede a concentração dos agentes que possam apresentar riscos para a saúde, tendo em atenção os valores-limite (n.º 1). A medição é repetida "periodicamente e sempre que se verifique qualquer alteração das condições" (n.º 2). O artigo não fixa um prazo em meses ou anos. Se um valor-limite for ultrapassado, tomam-se as medidas adequadas "o mais rapidamente possível" (n.º 3).</p>'

P_SAUDE = '<p>O empregador assegura a vigilância da saúde dos trabalhadores em relação aos quais a avaliação revele riscos (art. 14.º n.º 1) e toma as medidas preventivas propostas pelo médico responsável (n.º 4). Se um trabalhador tiver doença identificável ou efeito nocivo possivelmente provocado pela exposição, ou se for excedido um valor-limite, o empregador repete a avaliação, revê as medidas e assegura a vigilância contínua (art. 15.º n.º 1). Os trabalhadores têm acesso aos registos individuais de exposição e aos resultados que lhes digam respeito (art. 15.º n.º 3).</p>'

P_FORMACAO = '<p>Aos trabalhadores expostos e aos seus representantes para a segurança e saúde no trabalho, o empregador assegura informação, consulta e formação (n.º 1). A informação compreende, entre outros pontos: os dados da avaliação; a identificação, os riscos e os valores-limite dos agentes presentes; as fichas de dados de segurança; as precauções e medidas de emergência; o conteúdo dos recipientes e canalizações (n.º 2). A informação é prestada "oralmente ou por escrito" e atualizada periodicamente (n.º 3). A consulta abrange a aplicação do diploma e a formação incide sobre as precauções e medidas (n.º 4).</p>'

P_203 = ('<p>O que o texto lido mostra:</p>' + tbl(['Ponto', 'O que o texto lido mostra', 'Fonte'], [
  ['Entrada em vigor', 'a consolidada marca as alterações "em vigor a partir de 2026-11-02"', 'consolidada, arts. 1.º, 2.º, 4.º, 7.º, 11.º'],
  ['Chumbo', 'arts. 17.º a 22.º do DL 24/2012 "REVOGADO pelo/a Artigo 11.º do/a Decreto-Lei n.º 203/2026"', 'consolidada; DL 203/2026 art. 11.º'],
  ['Anexo II', 'revogado (DL 203/2026 art. 11.º alínea b))', 'DL 203/2026'],
  ['Art. 4.º n.º 2', 'revogado', 'consolidada; DL 203/2026 art. 11.º'],
  ['Alíneas d) e e) do art. 3.º', 'revogadas', 'consolidada; DL 203/2026 art. 11.º'],
  ['Anexo I', 'passa a ter a redação do anexo III do DL 203/2026 (art. 7.º)', 'DL 203/2026'],
  ['Diisocianatos', 'valores-limite transitórios até 31 de dezembro de 2028 (art. 10.º); o anexo I consolidado tem uma única linha (rótulo capturado "CO (10)"; a nota (10) diz "NCO refere-se aos grupos funcionais isocianato dos compostos de diisocianato") com a nota de que o "valor-limite de 10 μg NCO/m3" (8 horas) e "20μgNCO/m3" (curta duração) "são aplicáveis até 31 de dezembro de 2028"; as colunas da tabela não foram lidas com segurança', 'DL 203/2026; consolidada, anexo I'],
  ['Chumbo (novo texto)', 'DL 301/2000, arts. 17.º-B e 17.º-C aditados: exames anuais, semestrais ou trimestrais conforme o caso', 'DL 203/2026 art. 5.º']])
 + '<p>O DL 203/2026 também deu nova redação aos arts. 1.º, 2.º, 4.º, 7.º e 11.º (art. 6.º) e republicou o DL 24/2012 (art. 12.º n.º 2). Esta página cita o texto em vigor e não descreve as diferenças face à redação anterior, que não comparámos.</p>'
 '<p>Leitura nossa: quem usa diisocianatos deve confrontar a avaliação com o novo anexo I; o art. 7.º n.º 5 não refere expressamente a alteração de valores-limite como motivo de atualização.</p>')

P_COIMAS = ('<p>O regime é o do Código do Trabalho (DL 24/2012, art. 23.º n.º 1); o processo segue a Lei 107/2009 (art. 23.º n.º 2).</p>'
 + tbl(['Dever', 'Classificação', 'Artigo'], [
  ['Não avaliar os riscos quando há agentes perigosos (n.º 2)', 'muito grave', 'art. 7.º n.º 8'],
  ['Não registar, justificar, atualizar a avaliação ou incluir atividades específicas (n.os 3 a 6)', 'grave', 'art. 7.º n.º 8'],
  ['Não aplicar as medidas gerais de prevenção', 'muito grave', 'art. 9.º n.º 2'],
  ['Não aplicar as medidas específicas', 'muito grave', 'art. 10.º n.º 3'],
  ['Não tomar as medidas técnicas ou organizativas', 'muito grave', 'art. 11.º n.º 4'],
  ['Sem plano de ação, resposta imediata, vestuário de proteção e alarmes (n.os 1, 3, 4 e 5)', 'muito grave', 'art. 12.º n.º 7'],
  ['Sem exercícios periódicos e sem informação aos serviços de emergência (n.os 2 e 6)', 'grave', 'art. 12.º n.º 7'],
  ['Não medir, ou não repetir a medição, com valor-limite obrigatório excedido', 'muito grave', 'art. 13.º n.º 4'],
  ['Não tomar medidas após ultrapassagem de valor-limite indicativo', 'grave', 'art. 13.º n.º 4'],
  ['Vigilância da saúde e seu resultado', 'grave', 'arts. 14.º n.º 5 e 15.º n.º 5'],
  ['Informação, consulta e formação', 'grave', 'art. 16.º n.º 5'],
  ['Produzir, fabricar ou utilizar agente químico proibido (anexo IV), fora das autorizações do art. 6.º', 'muito grave', 'art. 5.º n.º 3']])
 + '<p>O art. 7.º n.º 8 classifica só os n.os 2 a 6; os n.os 1 e 7 não constam dessa classificação. O art. 13.º n.º 4 classifica os n.os 1 e 2 só quando é excedido o valor-limite obrigatório, e o n.º 3 só quando é excedido um valor-limite indicativo.</p>'
 '<p>' + UCNOTE + ' Valores em UC (Código do Trabalho, art. 554.º), para empresa com volume de negócios inferior a 500 000 euros:</p>'
 + tbl(['Escalão', 'Negligência', 'Dolo'], [
  ['Grave (n.º 3 alínea a))', '6 a 12 UC', '13 a 26 UC'],
  ['Muito grave (n.º 4 alínea a))', '20 a 40 UC', '45 a 95 UC']])
 + '<p>Para os outros escalões de volume de negócios, ver o guia das coimas laborais. O CT art. 556.º n.º 1 diz que os valores máximos das coimas muito graves do n.º 4 do art. 554.º "são elevados para o dobro em situação de violação de normas sobre trabalho de menores, segurança e saúde no trabalho" (entre outras). Leitura nossa: o DL 24/2012 é uma norma de segurança e saúde no trabalho, pelo que o dobro se aplicaria aos máximos muito graves da tabela, e os mínimos não mudam; não encontrámos decisão que o confirme.</p>')

P_EXEMPLO = '<p>Uma empresa de limpeza usa um desengordurante com ficha de dados de segurança. O responsável verifica se o produto é um agente químico perigoso (art. 7.º n.º 1), lê a ficha (art. 7.º n.º 2 alínea b)), regista a avaliação em papel ou em suporte digital com a justificação (n.º 3) e informa a equipa sobre o produto e as precauções (art. 16.º). Se a mudança de produto for uma alteração significativa, revê a avaliação (n.º 5 alínea a)). Este exemplo não é um modelo oficial e não prova que o desengordurante seja um agente químico perigoso: isso depende da definição do art. 3.º, alínea c).</p>'

P_ERROS = ('<ol>'
 '<li>Ter a ficha de dados de segurança e não ter a avaliação registada: o n.º 3 do art. 7.º pede registo e justificação.</li>'
 '<li>Começar a usar um produto novo antes de avaliar: o art. 7.º n.º 7 exige avaliação e medidas antes de iniciar a atividade.</li>'
 '<li>Não rever a avaliação quando o produto ou o método mudam: art. 7.º n.º 5 alínea a).</li>'
 '<li>Esquecer a manutenção e limpeza de equipamentos na avaliação: art. 7.º n.º 6.</li>'
 '<li>Tratar a formação como opcional: o art. 16.º n.º 5 classifica a falta como contraordenação grave.</li></ol>')

GUIDE = base('agentes-quimicos-dl-24-2012',
 title='Agentes químicos no trabalho: o que o empregador tem de avaliar, registar e informar (DL 24/2012)',
 desc='O Decreto-Lei 24/2012, alterado pelo DL 203/2026 desde 2 de novembro de 2026: avaliação de riscos registada, fichas de dados de segurança, medição, vigilância da saúde, formação e classificação das coimas, com perguntas respondidas com o texto da lei.',
 h1='Agentes químicos no trabalho: o que o empregador tem de avaliar, registar e informar (DL 24/2012)',
 lede='O Decreto-Lei n.º 24/2012 obriga o empregador a verificar se há agentes químicos perigosos no local de trabalho e, havendo, a avaliar os riscos e a registar essa avaliação em papel ou em suporte digital, tendo em conta as fichas de dados de segurança. Desde 2 de novembro de 2026 o diploma foi alterado pelo Decreto-Lei n.º 203/2026. Este guia reúne, artigo a artigo, a avaliação, as medidas de prevenção, a medição, a vigilância da saúde, a formação e a classificação das coimas, com perguntas respondidas com o texto da lei. É uma explicação prática, não aconselhamento jurídico.',
 take=['O empregador "deve avaliar os riscos e verificar a existência de agentes químicos perigosos no local de trabalho" (DL 24/2012, art. 7.º n.º 1). Se existirem, avalia os riscos tendo em conta, entre outros pontos, as "informações sobre segurança e saúde constantes das fichas de dados de segurança" (art. 7.º n.º 2 alínea b)).',
  '"A avaliação de riscos deve ser registada e devidamente justificada em suporte de papel ou digital" (art. 7.º n.º 3). Se os riscos não justificarem uma avaliação mais pormenorizada, a avaliação pode conter uma justificação do empregador (n.º 4).',
  'A avaliação é atualizada quando há alterações significativas, quando é ultrapassado o valor-limite de exposição profissional obrigatório ou o valor-limite biológico, ou quando a vigilância da saúde o justifique (art. 7.º n.º 5).',
  'O exercício de atividades que envolva agentes químicos perigosos "só pode ser iniciado após avaliação de riscos e execução das medidas preventivas adequadas" (art. 7.º n.º 7).',
  'Há ainda deveres de plano de ação para acidentes e emergências (art. 12.º), medição da concentração (art. 13.º), vigilância da saúde (arts. 14.º e 15.º) e informação, consulta e formação (art. 16.º).',
  'Desde 2 de novembro de 2026, o DL 203/2026 alterou este diploma: os arts. 17.º a 22.º (chumbo) foram revogados no DL 24/2012 e o anexo II foi revogado. O DL 203/2026 aditou ao DL 301/2000 uma secção "Exposição ao chumbo e seus compostos inorgânicos", com os arts. 17.º-B e 17.º-C (DL 203/2026, arts. 5.º e 8.º alínea d)).',
  'Cada artigo tem a sua classificação de contraordenação (leve, grave ou muito grave). Os valores das coimas estão em UC no Código do Trabalho.'],
 panels=[
  ('A quem se aplica', P_APLICA),
  ('A avaliação de riscos (art. 7.º)', P_AVAL),
  ('Medidas de prevenção (arts. 9.º a 11.º)', P_MEDIDAS),
  ('Acidentes, incidentes e emergências (art. 12.º)', P_EMERG),
  ('Medição da exposição (art. 13.º)', P_MEDICAO),
  ('Vigilância da saúde (arts. 14.º e 15.º)', P_SAUDE),
  ('Informação, consulta e formação (art. 16.º)', P_FORMACAO),
  ('O DL 203/2026: o que o texto lido mostra', P_203),
  ('Classificação das contraordenações e coimas em UC', P_COIMAS),
  ('Exemplo prático (exemplo ilustrativo, nosso)', P_EXEMPLO),
  ('Erros frequentes', P_ERROS),
  ('Fontes oficiais', SOURCES),
 ],
 faq=[
  ('O que é um agente químico perigoso?', 'Qualquer agente que cumpra os critérios de perigo do Regulamento (CE) 1272/2008, ou que, pelas suas propriedades e pela forma como é usado, possa apresentar riscos para a segurança e a saúde (art. 3.º alínea c)).'),
  ('A avaliação de riscos químicos tem de ser escrita?', 'Tem de ser "registada e devidamente justificada em suporte de papel ou digital" (art. 7.º n.º 3).'),
  ('Posso fazer uma avaliação simples?', 'Se a natureza e a dimensão dos riscos não justificarem uma avaliação mais pormenorizada, a avaliação "pode conter uma justificação do empregador" (art. 7.º n.º 4).'),
  ('Quando se atualiza?', 'Em alterações significativas, quando é ultrapassado o valor-limite obrigatório ou biológico, ou quando a vigilância da saúde o justifique (art. 7.º n.º 5). Não há prazo fixo em anos no artigo.'),
  ('Preciso da ficha de dados de segurança?', 'A avaliação deve ter em conta as fichas de dados de segurança (art. 7.º n.º 2 alínea b)) e a informação aos trabalhadores inclui as fichas fornecidas pelo fornecedor (art. 16.º n.º 2 alínea c)).'),
  ('Tenho de medir a concentração no ar?', 'O art. 13.º manda medir a concentração dos agentes que possam apresentar riscos para a saúde, repetindo "periodicamente". Em que casos concretos e com que método não está no artigo lido.'),
  ('Tenho de fazer vigilância da saúde?', 'Para os trabalhadores em relação aos quais a avaliação revele riscos. O art. 14.º n.º 1 aplica-se "Sem prejuízo das obrigações gerais em matéria de saúde no trabalho".'),
  ('Que formação é obrigatória?', 'Informação, consulta e formação aos expostos e aos seus representantes (art. 16.º). A duração em horas não está no artigo.'),
  ('O que mudou em novembro de 2026?', 'O DL 203/2026 alterou o diploma desde 2 de novembro de 2026: revogou os arts. 17.º a 22.º (chumbo) e o anexo II, e deu nova redação ao anexo I (valores-limite obrigatórios), com valores transitórios para diisocianatos até 31 de dezembro de 2028 (art. 10.º).'),
  ('Qual é a coima?', 'Depende do artigo (ver a tabela da classificação das contraordenações) e é fixada em UC pelo Código do Trabalho.'),
  ('Quem fiscaliza?', 'O art. 23.º n.º 1 manda aplicar o regime de contraordenações do Código do Trabalho e o n.º 2 o processo da Lei 107/2009. A entidade que fiscaliza não está nomeada nestes artigos.'),
  ('Posso fazer estes registos por WhatsApp ou Telegram?', 'Sim. Com o Quickler, quem está no local responde por WhatsApp ou Telegram com notas de voz, texto e fotos, e o registo fica pronto em PDF ou Word, no seu próprio formato. O conteúdo continua a ser responsabilidade de quem a lei obriga (a entidade empregadora ou o responsável de segurança).'),
  ('Quanto custa o Quickler?', PRICE),
 ])

# The problem / How Quickler solves it panels (17 Dec 2026).
from country_guides_solve import solve_panels
GUIDE['problem'], GUIDE['solve'] = solve_panels('pt', **{'pt': 'Uma avaliação registada e justificada, produto a produto', 'p': 'O DL 24/2012 diz que o empregador "deve avaliar os riscos e verificar a existência de agentes químicos perigosos no local de trabalho" (art. 7.º n.º 1) e que "A avaliação de riscos deve ser registada e devidamente justificada em suporte de papel ou digital" (art. 7.º n.º 3). Reunir as fichas de dados de segurança de cada produto e saber o que há em cada local é trabalho que se repete sempre que algo muda.', 'st': 'Uma ronda por produto e por local, com a ficha de dados de segurança à vista', 's1': 'Crie um Check a partir da sua lista de produtos ou do último relatório de avaliação (Word, PDF, Excel ou foto). Perguntas: produto e local de utilização, se a ficha de dados de segurança está à mão e a sua data, perigos indicados na ficha, tarefa e duração da exposição, medidas de prevenção em uso e se houve alteração significativa desde a última avaliação.', 's2': 'Envie o Check a quem faz a ronda em cada local, agora ou repetido nos dias que escolher.', 's3': 'Fotografa o rótulo e a ficha, e descreve a tarefa por mensagem de voz.', 's4': 'Por produto, o Registo guarda a foto do rótulo e da ficha, quem a enviou e quando, e o que foi dito sobre a exposição. As edições feitas na página ficam no histórico.', 's5': 'Partilhe o Link sem início de sessão, descarregue PDF ou Word no seu formato, ou uma folha de cálculo com a lista de produtos.', 'nots': 'Não avalia o risco, não lê a ficha por si, não mede a exposição e não fala por nenhuma autoridade.'})
