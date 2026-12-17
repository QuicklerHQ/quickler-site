# Portuguese law guide (5 Dec 2026), key coimas. Generated once from the reviewed note
# areas/website/country-notes/pt-coimas-laborais-uc-codigo-do-trabalho.md (gate log pt-coimas-laborais-uc-codigo-do-trabalho-gate.md); edit this file, not the note.
# Nothing under "Não confirmado" in the note is stated as fact here.
from country_guides_pt_common import base, PRICE, DL164, UCNOTE, LEI102, CT, dr, a

DL24 = dr('legislacao-consolidada/decreto-lei/2012-115495237', 'Decreto-Lei n.º 24/2012 (versão consolidada)')

def tbl(head, rows):
    return '<table><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table>'

SOURCES = '<p>Textos oficiais (Diário da República, lidos a 5 de dezembro de 2026): ' + ', '.join([CT, LEI102, DL24, DL164]) + '. A Lei n.º 107/2009 (processo das contraordenações laborais) não foi lida. Esta página é uma explicação prática, não aconselhamento jurídico.</p>'

H = ['Volume de negócios', 'Negligência', 'Dolo']
P_QUEM = ('<p>O empregador "é o responsável pelas contra-ordenações laborais, ainda que praticadas pelos seus trabalhadores no exercício das respectivas funções, sem prejuízo da responsabilidade cometida por lei a outros sujeitos" (n.º 1). Se o infrator for pessoa coletiva ou equiparada, os administradores, gerentes ou diretores respondem pelo pagamento da coima, solidariamente (n.º 3).</p>'
 '<p>Subcontratação: o contratante e o dono da obra, empresa ou exploração agrícola, bem como os respetivos gerentes, administradores ou diretores e as sociedades em relação de participações recíprocas, de domínio ou de grupo, "são solidariamente responsáveis pelo cumprimento das disposições legais e por eventuais violações cometidas pelo subcontratante que executa todo ou parte do contrato nas instalações daquele ou sob responsabilidade do mesmo, assim como pelo pagamento das respetivas coimas" (n.º 4, redação da Lei 28/2016, em vigor desde 2016-09-22).</p>')

P_ESCALOES = ('<p>"Para determinação da coima aplicável e tendo em conta a relevância dos interesses violados, as contra-ordenações laborais classificam-se em leves, graves e muito graves." Cada diploma diz, norma a norma, o escalão. Exemplos lidos:</p><ul>'
 '<li>Lei 102/2009 art. 111.º n.º 3 (comunicação à inspeção, em 24 horas, dos acidentes mortais e dos que evidenciem lesão física grave): grave.</li>'
 '<li>Lei 102/2009 art. 16.º n.º 4 (deveres dos n.os 2 e 3 do art. 16.º, como os da empresa utilizadora ou adjudicatária quando várias empresas trabalham no mesmo local): muito grave. O n.º 4 não classifica o dever geral de cooperar do n.º 1.</li>'
 '<li>DL 24/2012 art. 7.º n.º 8, na redação do DL 203/2026 (avaliação de riscos): muito grave a violação do n.º 2, grave a dos n.os 3 a 6.</li>'
 '<li>CT art. 552.º n.º 2 (não apresentar documentos à inspeção no prazo): leve.</li></ul>')

P_VALORES = ('<p>' + UCNOTE + ' Os valores do art. 554.º do Código do Trabalho são os seguintes.</p><p>Leve (n.º 2):</p>'
 + tbl(H, [['menos de 10 000 000 de euros', '2 a 5 UC', '6 a 9 UC'], ['10 000 000 de euros ou mais', '6 a 9 UC', '10 a 15 UC']])
 + '<p>Grave (n.º 3):</p>'
 + tbl(H, [['menos de 500 000 euros', '6 a 12 UC', '13 a 26 UC'], ['500 000 a menos de 2 500 000 euros', '7 a 14 UC', '15 a 40 UC'], ['2 500 000 a menos de 5 000 000 euros', '10 a 20 UC', '21 a 45 UC'], ['5 000 000 a menos de 10 000 000 euros', '12 a 25 UC', '26 a 50 UC'], ['10 000 000 de euros ou mais', '15 a 40 UC', '55 a 95 UC']])
 + '<p>Muito grave (n.º 4):</p>'
 + tbl(H, [['menos de 500 000 euros', '20 a 40 UC', '45 a 95 UC'], ['500 000 a menos de 2 500 000 euros', '32 a 80 UC', '85 a 190 UC'], ['2 500 000 a menos de 5 000 000 euros', '42 a 120 UC', '120 a 280 UC'], ['5 000 000 a menos de 10 000 000 euros', '55 a 140 UC', '145 a 400 UC'], ['10 000 000 de euros ou mais', '90 a 300 UC', '300 a 600 UC']])
 + '<p>Regras do volume de negócios (n.os 5 a 8): reporta-se ao ano civil anterior ao da infração; se a empresa não teve atividade nesse ano, conta o ano mais recente; no ano de início de atividade, aplicam-se os limites de menos de 500 000 euros; se o empregador não indicar o volume de negócios, aplicam-se os limites de 10 000 000 de euros ou mais.</p>')

P_SEM = '<p>Quando o agente "não tenha trabalhadores ao serviço ou, sendo pessoa singular, não exerça uma actividade com fins lucrativos", os valores são: leve 1 a 2 UC (negligência) ou 2 a 3,5 UC (dolo); grave 3 a 7 UC ou 7 a 14 UC; muito grave 10 a 25 UC ou 25 a 50 UC.</p>'

P_DOBRO = ('<p>"Os valores máximos das coimas aplicáveis a contra-ordenações muito graves previstas no n.º 4 do artigo 554.º são elevados para o dobro em situação de violação de normas sobre trabalho de menores, segurança e saúde no trabalho, direitos de estruturas de representação colectiva dos trabalhadores e direito à greve." O texto só nomeia os valores máximos do n.º 4 do art. 554.º (muito graves). Leitura nossa: os mínimos não mudam, e os graves, os leves e os valores do art. 555.º não são duplicados por este artigo.</p>'
 '<p>Regra geral, não só de segurança e saúde: "Em caso de pluralidade de agentes responsáveis pela mesma contra-ordenação é aplicável a coima correspondente à empresa com maior volume de negócios" (art. 556.º n.º 2).</p>'
 '<p>Exemplo ilustrativo, nosso (leitura nossa do art. 556.º n.º 1): para uma empresa com menos de 500 000 euros de volume de negócios, o máximo de 40 UC (negligência) e 95 UC (dolo) de uma infração muito grave em segurança e saúde passa a 80 UC e 190 UC. O mínimo não muda.</p>')

P_VARIOS = '<p>"Quando a violação da lei afectar uma pluralidade de trabalhadores individualmente considerados, o número de contra-ordenações corresponde ao número de trabalhadores concretamente afectados" (n.º 1). A violação afeta uma pluralidade quando os trabalhadores "foram expostos a uma situação concreta de perigo ou sofreram dano" (n.º 2). A pluralidade dá origem a um processo e a uma coima única que "não pode exceder o dobro da coima máxima aplicável em concreto" (n.º 3). Se o agente obteve benefício económico, este é tido em conta (n.º 4).</p>'

P_MEDE = '<p>Além do regime geral, contam a medida do incumprimento das recomendações de um auto de advertência e a coação, falsificação, simulação ou outro meio fraudulento (art. 559.º n.º 1). Em segurança e saúde, contam também os princípios gerais de prevenção, a permanência ou transitoriedade da infração, o número de trabalhadores potencialmente afetados e as medidas e instruções adotadas pelo empregador para prevenir os riscos (n.º 2). O desrespeito de medidas recomendadas em auto de advertência é ponderado, designadamente, para aferir se houve dolo (art. 557.º).</p>'

P_REINC = ('<ul>'
 '<li>Reincidência: quem comete uma infração grave com dolo ou uma muito grave depois de condenado por outra grave com dolo ou muito grave, se entre as duas não decorreu prazo superior ao da prescrição da primeira (art. 561.º n.º 1). "Os limites mínimo e máximo da coima são elevados em um terço do respectivo valor", e a coima não pode ser inferior à aplicada pela infração anterior desde que os limites desta não sejam superiores aos da nova (n.º 2).</li>'
 '<li>Publicidade: "No caso de contra-ordenação muito grave ou reincidência em contra-ordenação grave, praticada com dolo ou negligência grosseira, é aplicada ao agente a sanção acessória de publicidade" (art. 562.º n.º 1). O texto não deixa claro se "praticada com dolo ou negligência grosseira" se aplica também à muito grave ou só à reincidência em grave; não foi confirmado. Consiste na inclusão em registo público, na página eletrónica do serviço com competência inspetiva, de um extrato com a caracterização da contraordenação, a norma violada, a identificação do infrator, o setor de atividade, o lugar da infração e a sanção aplicada (n.º 3).</li>'
 '<li>Em reincidência dessas infrações, tendo em conta os efeitos gravosos para o trabalhador ou o benefício económico retirado pelo empregador, podem ainda ser aplicadas a interdição do exercício de atividade no estabelecimento, unidade fabril ou estaleiro onde se verificou a infração, até dois anos, e a privação do direito de participar em arrematações ou concursos públicos, até dois anos (n.º 2).</li>'
 '<li>A publicidade pode ser dispensada, tendo em conta as circunstâncias da infração, se a coima for paga de imediato e não houver infração grave ou muito grave nos cinco anos anteriores (art. 563.º n.º 1); esta dispensa não se aplica à contraordenação do art. 29.º n.º 5 (assédio) (n.º 3). A publicidade é eliminada do registo um ano depois, se não houver nova condenação por infração grave ou muito grave (n.º 2).</li></ul>')

P_PAGAR = '<p>"Sempre que a contra-ordenação laboral consista na omissão de um dever, o pagamento da coima não dispensa o infractor do seu cumprimento se este ainda for possível" (n.º 1). A decisão pode conter a ordem de pagamento de quantias em dívida ao trabalhador (n.º 2).</p>'

P_DESTINO = '<p>Em processo instruído pelo serviço com competência inspetiva, metade da coima reverte para este; o restante vai, em matéria de segurança e saúde no trabalho, para o Fundo de Acidentes de Trabalho (art. 566.º n.º 1). A Lei 102/2009 manda aplicar a estas infrações "o regime geral das contraordenações laborais previsto nos artigos 548.º a 566.º do Código do Trabalho" (art. 115.º n.º 1) e o processo da Lei 107/2009 (n.º 2).</p>'

P_UC = '<p>O art. 554.º n.º 9 diz apenas que UC "corresponde à unidade de conta processual". Esta página não indica valor em euros. Para o empregador, a regra prática é: ler a coima em UC e não multiplicar por nenhum valor até haver ato oficial lido.</p>'

P_EXEMPLO = '<p>Uma empresa com 300 000 euros de volume de negócios no ano anterior falha, por negligência, o dever classificado como grave. Pelo art. 554.º n.º 3 alínea a), o intervalo é de 6 a 12 UC. Se o mesmo dever fosse muito grave, o intervalo seria de 20 a 40 UC pelo n.º 4 alínea a), e, sendo norma de segurança e saúde, o máximo passaria a 80 UC pelo art. 556.º n.º 1 (leitura nossa: o mínimo fica em 20 UC). Este exemplo não é um modelo oficial nem uma previsão do que seria aplicado.</p>'

P_ERROS = ('<ol>'
 '<li>Usar o volume de negócios do ano da infração: a lei diz o ano civil anterior (art. 554.º n.º 5).</li>'
 '<li>Pensar que quem subcontrata nunca responde: o art. 551.º n.º 4 fixa responsabilidade solidária do contratante e do dono da obra pelas violações do subcontratante que executa o contrato nas suas instalações ou sob a sua responsabilidade.</li>'
 '<li>Pensar que pagar resolve: o dever omitido mantém-se (art. 564.º n.º 1).</li>'
 '<li>Converter UC em euros com um valor antigo, sem ato oficial lido que o confirme.</li>'
 '<li>Ignorar a publicidade: o art. 562.º n.º 1 prevê a sanção acessória de publicidade nas muito graves e na reincidência em grave (com a dúvida de leitura indicada na secção da reincidência).</li></ol>')

GUIDE = base('coimas-laborais-contraordenacoes',
 title='Coimas laborais em UC: como se calculam, quem responde e o que agrava (Código do Trabalho)',
 desc='Os arts. 548.º a 566.º do Código do Trabalho: escalões leve, grave e muito grave, valores em UC por volume de negócios e grau de culpa, dobro dos máximos das coimas muito graves em segurança e saúde, reincidência, publicidade e perguntas respondidas com o texto da lei.',
 h1='Coimas laborais em UC: como se calculam, quem responde e o que agrava (Código do Trabalho)',
 lede='Uma contraordenação laboral é classificada como leve, grave ou muito grave, e a coima depende desse escalão, do volume de negócios da empresa e do grau de culpa. Os valores estão em UC, a unidade de conta processual, nos arts. 548.º a 566.º do Código do Trabalho. Este guia reúne, com o texto da lei, os escalões, as tabelas em UC, quem responde, o dobro dos máximos das coimas muito graves em segurança e saúde, a reincidência e a publicidade. É uma explicação prática, não aconselhamento jurídico.',
 take=['"Constitui contra-ordenação laboral o facto típico, ilícito e censurável que consubstancie a violação de uma norma que consagre direitos ou imponha deveres a qualquer sujeito no âmbito de relação laboral e que seja punível com coima" (CT art. 548.º).',
  'Há três escalões: leves, graves e muito graves (art. 553.º). A negligência é sempre punível (art. 550.º).',
  'O valor da coima depende do escalão, do volume de negócios da empresa e do grau de culpa (art. 554.º n.º 1). Os valores estão em UC: "A sigla UC corresponde à unidade de conta processual" (n.º 9).',
  'O volume de negócios é o do ano civil anterior ao da infração (n.º 5); se a empresa não teve atividade nesse ano, conta o do ano mais recente (n.º 6). No ano de início de atividade aplicam-se os limites da empresa com menos de 500 000 euros (n.º 7). Se o empregador não indicar o volume de negócios, aplicam-se os limites da empresa com 10 000 000 de euros ou mais (n.º 8).',
  'Nas violações de normas de segurança e saúde no trabalho (e também de trabalho de menores, direitos de estruturas de representação coletiva e direito à greve), os máximos das coimas muito graves do art. 554.º n.º 4 "são elevados para o dobro" (art. 556.º n.º 1).',
  'O empregador responde mesmo que a infração seja cometida por trabalhadores no exercício de funções (art. 551.º n.º 1); se o infrator for pessoa coletiva ou equiparada, os administradores, gerentes ou diretores respondem solidariamente pelo pagamento da coima (n.º 3).',
  'Pagar a coima não dispensa de cumprir o dever omitido, se ainda for possível (art. 564.º n.º 1).'],
 panels=[
  ('Quem responde (art. 551.º)', P_QUEM),
  ('Os escalões (art. 553.º) e a negligência (art. 550.º)', P_ESCALOES),
  ('Valores em UC (art. 554.º)', P_VALORES),
  ('Quem não tem trabalhadores (art. 555.º)', P_SEM),
  ('Segurança e saúde: o dobro dos máximos (art. 556.º)', P_DOBRO),
  ('Vários trabalhadores afetados (art. 558.º)', P_VARIOS),
  ('Como se mede a coima (art. 559.º) e o dolo (art. 557.º)', P_MEDE),
  ('Reincidência e sanções acessórias (arts. 561.º a 563.º)', P_REINC),
  ('Pagar não dispensa cumprir (art. 564.º)', P_PAGAR),
  ('Destino do dinheiro (art. 566.º) e regime aplicável a outras leis', P_DESTINO),
  ('O valor da UC', P_UC),
  ('Exemplo prático (exemplo ilustrativo, nosso)', P_EXEMPLO),
  ('Erros frequentes', P_ERROS),
  ('Fontes oficiais', SOURCES),
 ],
 faq=[
  ('O que significa UC?', '"A sigla UC corresponde à unidade de conta processual" (art. 554.º n.º 9).'),
  ('Quanto vale uma UC em euros?', 'Esta página não indica valor em euros: as coimas leem-se em UC (art. 554.º n.º 9).'),
  ('Quais são os escalões?', 'Leves, graves e muito graves (art. 553.º).'),
  ('A negligência também é punida?', 'Sim: "A negligência nas contra-ordenações laborais é sempre punível" (art. 550.º).'),
  ('Que volume de negócios conta?', 'O do ano civil anterior ao da infração (art. 554.º n.º 5).'),
  ('E se a empresa começou este ano?', 'Aplicam-se os limites da empresa com menos de 500 000 euros de volume de negócios (art. 554.º n.º 7).'),
  ('E se não indicar o volume de negócios?', 'Aplicam-se os limites da empresa com 10 000 000 de euros ou mais (art. 554.º n.º 8).'),
  ('Em segurança e saúde, a coima é maior?', 'Os máximos das muito graves (art. 554.º n.º 4) são elevados para o dobro (art. 556.º n.º 1). Os mínimos e os outros escalões não são referidos nesse artigo; leitura nossa: não mudam.'),
  ('Quem paga se a infração for de um trabalhador?', 'O empregador responde (art. 551.º n.º 1). Se for pessoa coletiva ou equiparada, os administradores, gerentes ou diretores respondem solidariamente pelo pagamento da coima (n.º 3).'),
  ('O dono da obra responde pelo subempreiteiro?', 'O contratante e o dono da obra são solidariamente responsáveis pelo cumprimento das disposições legais e pelas violações cometidas pelo subcontratante que executa o contrato nas suas instalações ou sob a sua responsabilidade, e pelas coimas (art. 551.º n.º 4).'),
  ('Se houver vários trabalhadores afetados?', 'Há uma contraordenação por trabalhador concretamente afetado, com uma coima única que não pode exceder o dobro da coima máxima aplicável em concreto (art. 558.º n.os 1 e 3).'),
  ('O que é a publicidade da condenação?', 'A inclusão de um extrato da decisão condenatória num registo público na página eletrónica do serviço com competência inspetiva (art. 562.º n.º 3).'),
  ('Posso pagar e ficar livre da obrigação?', 'Não, se o cumprimento ainda for possível (art. 564.º n.º 1).'),
  ('Quem fica com o dinheiro das coimas de segurança e saúde?', 'Em processo instruído pelo serviço inspetivo, metade para este e o restante para o Fundo de Acidentes de Trabalho (art. 566.º n.º 1).'),
  ('Posso fazer estes registos por WhatsApp ou Telegram?', 'Sim. Com o Quickler, quem está no local responde por WhatsApp ou Telegram com notas de voz, texto e fotos, e o registo fica pronto em PDF ou Word, no seu próprio formato. O conteúdo continua a ser responsabilidade de quem a lei obriga (a entidade empregadora ou o responsável de segurança).'),
  ('Quanto custa o Quickler?', PRICE),
 ])

# The problem / How Quickler solves it panels (17 Dec 2026).
from country_guides_solve import solve_panels
GUIDE['problem'], GUIDE['solve'] = solve_panels('pt', **{'pt': 'Saber que deveres tem, e mostrar que os acompanha', 'p': 'A coima laboral depende do escalão, do volume de negócios e do grau de culpa (Código do Trabalho, art. 554.º, n.º 1), e pagar a coima não dispensa de cumprir o dever omitido, se ainda for possível (art. 564.º, n.º 1). O mais útil é saber que deveres tem cada semana, e ter à mão, por data, o que foi feito.', 'st': 'Um registo datado dos deveres que a sua empresa acompanha', 's1': 'Esta página trata de coimas e não de uma visita ao local, por isso o Check serve de lista de acompanhamento. Crie-o a partir das listas de deveres dos guias que lhe interessam, com uma pergunta por dever: feito ou não, data, quem fez e foto do documento ou do registo.', 's2': 'Envie o Check ao responsável de cada área e repita-o nos dias que escolher.', 's3': 'Responde com mensagem de voz, texto ou foto do documento, pela ordem que quiser.', 's4': 'Cada resposta fica com a sua foto, quem a enviou e quando, e as edições ficam no histórico.', 's5': 'Partilhe o Link sem início de sessão, ou descarregue PDF, Word, folha de cálculo ou CSV para a lista de deveres.', 'nots': 'Não calcula coimas, não diz que escalão se aplica e não aconselha juridicamente.'})
