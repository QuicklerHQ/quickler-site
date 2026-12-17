# Portuguese law guide (5 Dec 2026), key pt_relatorio. Generated once from the reviewed note
# areas/website/country-notes/pt-relatorio-unico.md (gate log pt-relatorio-unico-gate.md); edit this file, not the note.
# Nothing under "Não confirmado" in the note is stated as fact here. Fines in UC only (UCNOTE once, in the fines panel).
from country_guides_pt_common import base, PRICE, DL164, UCNOTE, CT, LEI102, dr, a, p, ul

LEI105 = dr('legislacao-consolidada/lei/2009-34514275', 'Lei n.º 105/2009 (versão consolidada)')
PORT55 = dr('detalhe/portaria/55-2010-616793', 'Portaria n.º 55/2010, de 21 de janeiro')
PORT55M = dr('analise-juridica/modificacoes/portaria/55-2010-616793', 'Portaria n.º 55/2010, página de modificações')
RCP = dr('legislacao-consolidada/decreto-lei/2008-34454975', 'Regulamento das Custas Processuais (versão consolidada)')

SOURCES = '<p>Textos oficiais (Diário da República, lidos a 5 de dezembro de 2026): ' + ', '.join([DL164, LEI105, PORT55, PORT55M, LEI102, CT, RCP]) + '. Esta página é uma explicação prática, não aconselhamento jurídico.</p>'

def tbl(head, rows):
    h = ''.join(f'<th>{x}</th>' for x in head)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'

TH = ['Volume de negócios (euros)', 'Negligência', 'Dolo']

P_QUEM = p(
 'O "empregador" (Lei 105/2009, art. 32.º, n.º 1). A Portaria 55/2010 diz que "os empregadores envolvidos ... são os mesmos que são abrangidos pelo Código do Trabalho e pela legislação específica dele decorrente" (preâmbulo, que não é norma).',
 'O texto lido não tem limiar de dimensão nem lista de setores. A forma de entrega por empregadores com regimes especiais (Administração Pública, trabalho doméstico, entidades sem trabalhadores) não foi lida: não foi confirmada.')

P_CONTEM = p('O art. 32.º, n.º 1, lista: remunerações, duração do trabalho, trabalho suplementar, contratação a termo, formação profissional, segurança e saúde no trabalho e quadro de pessoal. O preâmbulo da portaria explica que a informação reúne o quadro de pessoal, a comunicação trimestral da celebração e cessação de contratos a termo, a relação semestral dos trabalhadores que prestaram trabalho suplementar, o relatório da formação profissional contínua, o relatório da atividade anual dos serviços de SST e o balanço social, e inclui ainda greves e informação sobre os prestadores de serviço.',
 'Outros artigos que mandam incluir elementos no relatório:') + ul([
 '<strong>Formação contínua:</strong> "O empregador deve incluir os elementos sobre a formação contínua assegurada em cada ano no quadro da informação sobre a actividade social da empresa" (Lei 105/2009, art. 15.º). A Portaria 55/2010, art. 4.º, n.º 3, refere o "anexo C do relatório único, sobre formação contínua".',
 '<strong>Segurança e saúde no trabalho:</strong> "informação sobre a actividade anual desenvolvida pelo serviço de segurança e de saúde no trabalho em cada estabelecimento" (Lei 102/2009, art. 112.º).',
 '<strong>Prestadores de serviço:</strong> a portaria refere a informação sobre quem esteja vinculado por contrato de prestação de serviço, "incluído no anexo F" (Portaria, art. 5.º, texto original de 2010). A redação dada pela Portaria 108-A/2011 não foi lida: não foi confirmada.',
 '<strong>Contratos a termo:</strong> o Código do Trabalho, art. 144.º, n.º 2, manda comunicar à inspeção, "nos termos previstos em portaria", o motivo justificativo da celebração e a cessação (leve, n.º 5). O preâmbulo da portaria do relatório único (que não é norma) diz que o relatório reúne informações até agora dispersas, entre elas a comunicação trimestral de contratos a termo; não afirmamos que a substitua, e a portaria específica de comunicação de contratos a termo não foi lida.']) + p(
 'O conteúdo exato (quadros, campos, anexos A a F) está no anexo da Portaria 55/2010, mostrado no Diário da República como "(ver documento original)": não foi lido. Das letras dos anexos, só C (formação contínua) e F (prestadores de serviço) aparecem no texto da portaria que lemos; não afirmamos o que contém cada um dos outros.',
 'O art. 2.º, n.os 2 e 3, da portaria diz que o conteúdo pode ser desenvolvido por decisão do serviço com competência inspetiva (com o organismo da saúde quanto ao serviço de SST) e que o conteúdo desenvolvido, as instruções e os elementos auxiliares são disponibilizados "no sítio" desse serviço. Esses elementos não foram lidos.')

P_QUANDO = tbl(['Passo', 'Regra', 'Fonte'], [
 ['Entrega', 'por meio informático', 'Lei 105/2009, art. 32.º, n.º 2; Portaria, art. 4.º, n.º 1'],
 ['Prazo', 'de 16 de março a 15 de abril do ano seguinte àquele a que respeita', 'Portaria, art. 4.º, n.º 1'],
 ['Conteúdo desenvolvido', 'entregue dois anos após a sua disponibilização', 'Portaria, art. 4.º, n.º 2'],
 ['Visto do trabalho suplementar', 'antes de entregar, "promover o visto da relação nominal"', 'Portaria, art. 3.º; Código do Trabalho, art. 231.º, n.º 7'],
 ['Conhecimento prévio', 'à comissão de trabalhadores ou, na falta, comissão intersindical ou sindical; 15 dias para corrigir', 'Lei 105/2009, art. 32.º, n.º 3'],
 ['Informação individualizada', 'dada a conhecer aos trabalhadores em causa, 15 dias para corrigir', 'art. 32.º, n.º 4'],
 ['Disponibilizar e enviar', 'aos trabalhadores e, no prazo da portaria, ao serviço inspetivo; aos sindicatos representativos que o solicitem, à comissão de trabalhadores e aos representantes dos trabalhadores para a SST (estes na parte das suas matérias); às associações de empregadores na Concertação Social que o solicitem', 'art. 32.º, n.º 5'],
 ['Pedidos de sindicatos e associações', 'até 10 dias antes do início do prazo', 'art. 32.º, n.º 6'],
 ['Dados nominativos', 'a informação prestada aos representantes dos empregadores ou dos trabalhadores é expurgada de elementos nominativos, "excluindo o sexo"; o n.º 8 excetua "as remunerações em relação aos sindicatos e ao serviço competente para proceder ao apuramento estatístico" (a leitura exata desta exceção não foi confirmada)', 'art. 32.º, n.º 8'],
 ['Conservação', 'cinco anos', 'art. 32.º, n.º 9'],
]) + p(
 'O prazo de 16 de março a 15 de abril é o do texto da portaria. Não encontrámos texto oficial sobre prorrogações ou datas fixadas para cada ano por despacho; não afirmamos o prazo de um ano concreto. Como o conhecimento prévio do n.º 3 do art. 32.º é "previamente ao prazo constante da portaria", a preparação começa antes de 16 de março.')

P_DOCS = tbl(['Informação do relatório', 'Documento de origem na empresa', 'Regra que o torna obrigatório'], [
 ['Quadro de pessoal, remunerações', 'mapa do pessoal, recibos', 'Lei 105/2009, art. 32.º, n.º 1'],
 ['Duração do trabalho', 'registo dos tempos de trabalho', 'Código do Trabalho, art. 202.º (cinco anos)'],
 ['Trabalho suplementar', 'registo de trabalho suplementar e relação nominal visada', 'Código do Trabalho, art. 231.º, n.os 1, 7, 8'],
 ['Contratos a termo', 'cópias dos contratos e comunicações', 'Código do Trabalho, art. 144.º'],
 ['Formação contínua', 'plano e certificados da formação', 'Código do Trabalho, art. 131.º; Lei 105/2009, art. 15.º'],
 ['SST: atividade anual do serviço', 'relatório do serviço de SST', 'Lei 102/2009, art. 112.º'],
 ['Prestadores de serviço', 'lista de contratos de prestação de serviço', 'Portaria, art. 5.º (anexo F)'],
]) + p('A coluna do meio é o nosso mapa de documentos (leitura nossa); a coluna da direita é a regra que a lei indica.')

P_PARTILHA = p('O art. 32.º, n.º 5, manda o empregador "disponibilizar a informação aos trabalhadores da empresa" (redação consolidada) e enviá-la, no prazo da portaria:') + '<ol><li>ao serviço inspetivo;</li><li>aos sindicatos representativos que a solicitem, à comissão de trabalhadores e aos representantes dos trabalhadores para a SST, estes na parte das suas matérias;</li><li>às associações de empregadores representadas na Comissão Permanente de Concertação Social que a solicitem.</li></ol>' + p(
 'O serviço inspetivo envia a informação ao serviço estatístico (n.º 7). Violação do n.º 5: grave (n.º 10).')

P_COIMAS = p(
 'O art. 32.º, n.º 10, da Lei 105/2009: "Constitui contra-ordenação muito grave a violação do disposto no n.º 8, na parte respeitante ao empregador, contra-ordenação grave a violação do disposto no n.º 5 e contra-ordenação leve a violação do disposto nos n.os 3, 4 e 9." Assim:') + ul([
 'não entregar (ou não enviar às entidades do n.º 5): <strong>grave</strong>;',
 'não dar conhecimento prévio à comissão de trabalhadores ou aos trabalhadores, ou não conservar cinco anos: <strong>leve</strong>;',
 'não expurgar elementos nominativos na informação dada aos representantes dos empregadores ou dos trabalhadores: <strong>muito grave</strong> ("na parte respeitante ao empregador"; salvo a exceção do próprio n.º 8).']) + p(
 UCNOTE + ' Os valores são os do Código do Trabalho, art. 554.º. O dobro do art. 556.º, n.º 1, não se aplica porque o relatório único não é norma de segurança e saúde, de menores, de estruturas de representação ou de greve (leitura nossa).',
 '<strong>Leve</strong> (Código do Trabalho, art. 554.º, n.º 2)') + tbl(TH, [
 ['inferior a 10 000 000', '2 a 5 UC', '6 a 9 UC'],
 ['10 000 000 ou mais', '6 a 9 UC', '10 a 15 UC']]) + p(
 '<strong>Grave</strong> (art. 554.º, n.º 3)') + tbl(TH, [
 ['inferior a 500 000', '6 a 12 UC', '13 a 26 UC'],
 ['500 000 a menos de 2 500 000', '7 a 14 UC', '15 a 40 UC'],
 ['2 500 000 a menos de 5 000 000', '10 a 20 UC', '21 a 45 UC'],
 ['5 000 000 a menos de 10 000 000', '12 a 25 UC', '26 a 50 UC'],
 ['10 000 000 ou mais', '15 a 40 UC', '55 a 95 UC']]) + p(
 '<strong>Muito grave sem duplicação</strong> (norma que não é de segurança e saúde, de menores, de estruturas de representação ou de greve; art. 554.º, n.º 4, sem o art. 556.º)') + tbl(TH, [
 ['inferior a 500 000', '20 a 40 UC', '45 a 95 UC'],
 ['500 000 a menos de 2 500 000', '32 a 80 UC', '85 a 190 UC'],
 ['2 500 000 a menos de 5 000 000', '42 a 120 UC', '120 a 280 UC'],
 ['5 000 000 a menos de 10 000 000', '55 a 140 UC', '145 a 400 UC'],
 ['10 000 000 ou mais', '90 a 300 UC', '300 a 600 UC']]) + p(
 'Quando a violação afeta uma pluralidade de trabalhadores, o número de contraordenações corresponde ao número de trabalhadores "concretamente afectados" (art. 558.º, n.º 1); se isto se aplica à falta do relatório não foi confirmado. A falta de comunicação à inspeção de documentos pedidos é leve (art. 552.º).',
 'A comunicação dos contratos a termo à inspeção (Código do Trabalho, art. 144.º, n.º 2) é contraordenação leve (n.º 5). A falta de comunicação à inspeção da relação nominal de trabalho suplementar, visada (art. 231.º, n.º 7), é grave (n.º 9). A falta do visto previsto no art. 3.º da portaria não tem classificação própria no texto lido.')

P_EXEMPLO = p(
 'Empresa inventada para o exemplo: "Serralharia Pinto, Lda.", 18 trabalhadores, volume de negócios de 1 400 000 euros no ano passado, sem comissão de trabalhadores e com comissão sindical.') + '<ol>' + ''.join(f'<li>{x}</li>' for x in [
 'Fevereiro: o gestor reúne quadro de pessoal, remunerações de 2026, relação de trabalho suplementar do ano (registo do art. 231.º), certificados de formação e relatório do serviço de SST.',
 'Antes de 16 de março: como não tem comissão de trabalhadores, dá conhecimento da informação à comissão intersindical ou sindical (art. 32.º, n.º 3), que têm 15 dias para pedir correções. Dá a conhecer aos trabalhadores a parte individual (n.º 4).',
 'Promove o visto da relação nominal de trabalho suplementar (Portaria, art. 3.º).',
 'Entre 16 de março e 15 de abril de 2027: entrega o relatório por via informática (Portaria, art. 4.º, n.º 1), tendo confirmado o prazo desse ano.',
 'Envia, a pedido, à associação sindical e às associações de empregadores; a informação dada a representantes é expurgada de elementos nominativos, salvo a exceção do próprio n.º 8 (art. 32.º, n.º 8).',
 'Guarda a informação enviada cinco anos (n.º 9).',
 'Se não entregasse: grave (n.º 10). Para 1 400 000 euros de volume de negócios, por negligência, 7 a 14 UC (Código do Trabalho, art. 554.º, n.º 3, alínea b)).']) + '</ol>' + p(
 'O que este exemplo não prova: não é um caso real, não diz que a empresa ou o prazo de 2027 estejam confirmados, e não decide se a empresa está obrigada nem que coima seria aplicada.')

P_ERROS = ul([
 'Entregar na última hora sem ter dado conhecimento prévio à comissão de trabalhadores ou aos delegados (n.os 3 e 4).',
 'Entregar sem o visto da relação nominal de trabalho suplementar (Portaria, art. 3.º).',
 'Enviar a sindicatos ou associações uma versão com elementos nominativos sem ver o que a exceção do n.º 8 permite.',
 'Não guardar cópia do que enviou durante cinco anos (n.º 9).',
 'Supor que a falta de trabalhadores a tempo inteiro dispensa: o texto lido não cria essa isenção.',
 'Usar o prazo de um ano passado sem confirmar o prazo do ano em curso.'])

FAQ = [
 ('O que é o relatório único?', 'O modelo da informação anual sobre a atividade social da empresa que o empregador entrega ao serviço com competência inspetiva (Portaria 55/2010, arts. 1.º e 2.º, n.º 1; Lei 105/2009, art. 32.º).'),
 ('Quem tem de entregar?', 'O empregador (art. 32.º, n.º 1). O texto lido não tem limiar de dimensão.'),
 ('Quando se entrega?', '"Durante o período de 16 de Março a 15 de Abril do ano seguinte àquele a que respeita" (Portaria, art. 4.º, n.º 1). Prorrogações ou datas anuais não foram lidas.'),
 ('Como se entrega?', 'Por meio informático (art. 32.º, n.º 2; Portaria, art. 4.º, n.º 1). O sítio concreto e as instruções não foram lidos.'),
 ('O que tem de conter?', 'Remunerações, duração do trabalho, trabalho suplementar, contratação a termo, formação profissional, SST e quadro de pessoal (art. 32.º, n.º 1). O detalhe está no anexo da portaria, que não foi lido.'),
 ('O que é o visto do trabalho suplementar?', 'Antes de entregar, o empregador "deve promover o visto da relação nominal dos trabalhadores que prestaram trabalho suplementar durante o ano civil anterior" (Portaria, art. 3.º). O Código do Trabalho, art. 231.º, n.º 7, diz que a relação é visada pela comissão de trabalhadores ou, na sua falta, pelo sindicato em caso de trabalhador filiado.'),
 ('Tenho de mostrar o relatório aos trabalhadores antes?', 'À comissão de trabalhadores (ou comissão intersindical ou sindical), antes do prazo, para correções em 15 dias (art. 32.º, n.º 3); e aos trabalhadores em causa, quanto à informação individualizada (n.º 4).'),
 ('Quem recebe cópia?', 'Os trabalhadores (disponibilização), o serviço inspetivo e ainda os sindicatos representativos (a pedido), a comissão de trabalhadores, os representantes de SST (matérias da sua competência) e, a pedido, as associações de empregadores na Concertação Social (art. 32.º, n.º 5).'),
 ('Posso enviar o relatório completo a um sindicato?', 'Não sem cuidado: a informação prestada aos representantes dos empregadores ou dos trabalhadores é expurgada de elementos nominativos, "excluindo o sexo"; o n.º 8 excetua "as remunerações em relação aos sindicatos e ao serviço competente para proceder ao apuramento estatístico" (a leitura exata desta exceção não foi confirmada) (art. 32.º, n.º 8). Violação: muito grave (n.º 10).'),
 ('Quanto tempo guardo a informação enviada?', 'Cinco anos (art. 32.º, n.º 9). Violação: leve.'),
 ('Que coima arrisco por não entregar?', 'Violação do n.º 5: grave. Para menos de 500 000 euros de volume de negócios, por negligência, 6 a 12 UC; por dolo, 13 a 26 UC (Código do Trabalho, art. 554.º, n.º 3, alínea a)). Outros escalões na secção Coimas. O valor da UC em euros depois de 1 de dezembro de 2026 não foi confirmado.'),
 ('E se não der conhecimento prévio aos representantes?', 'Leve (n.º 10), 2 a 5 UC por negligência, para menos de 10 000 000 euros de volume de negócios (Código do Trabalho, art. 554.º, n.º 2, alínea a)).'),
 ('O relatório substitui outras comunicações?', 'O preâmbulo da portaria diz que reúne informações antes dispersas (quadro de pessoal, comunicação trimestral de contratos a termo, relação semestral de trabalho suplementar, relatório de formação, relatório do serviço de SST, balanço social). O preâmbulo não é norma; não afirmamos quais comunicações específicas se mantêm.'),
 ('Tenho de comunicar contratos a termo à inspeção separadamente?', 'O Código do Trabalho, art. 144.º, n.º 2, manda comunicar "nos termos previstos em portaria" ao serviço inspetivo. Qual a portaria atual e se o relatório único a substitui, não lemos. Falta de comunicação: leve (n.º 5).'),
 ('Onde entra a formação?', 'Elementos da formação contínua do ano vão no relatório (Lei 105/2009, art. 15.º); a portaria refere o anexo C. O Código do Trabalho, art. 131.º, n.º 2, dá a cada trabalhador 40 horas anuais de formação contínua e o n.º 5 manda formar pelo menos 10 % dos trabalhadores por ano (grave, n.º 10).'),
 ('Onde entra a segurança e saúde no trabalho?', 'O empregador presta, no quadro do relatório, a informação sobre a atividade anual do serviço de SST em cada estabelecimento (Lei 102/2009, art. 112.º).'),
 ('E os prestadores de serviço?', 'O texto original da portaria (art. 5.º) põe essa informação no anexo F, a prestar a partir de 2011 com referência a 2010. O art. 5.º foi alterado pela Portaria 108-A/2011, cuja redação não lemos: não confirmado.'),
 ('O prazo pode mudar?', 'O art. 4.º, n.º 1, da portaria fixa 16 de março a 15 de abril. Não lemos nenhum ato que o altere nem datas anuais; a Portaria 108-A/2011 alterou só o art. 5.º. Confirmar sempre o prazo do ano em curso.'),
 ('A informação é pública?', 'O serviço inspetivo remete a informação ao serviço competente para o apuramento estatístico, em articulação com o INE (art. 32.º, n.º 7). O dever de expurgar elementos nominativos do n.º 8 é sobre a informação dada aos representantes dos empregadores ou dos trabalhadores; o serviço estatístico aparece na exceção. Não lemos mais sobre divulgação.'),
 ('O relatório inclui greves?', 'Segundo o preâmbulo da portaria, sim, a informação anual inclui aspetos relativos a greves (preâmbulo, não norma). O conteúdo exato está no anexo, que não foi lido.'),
 ('Uma empresa sem trabalhadores entrega?', 'O texto lido fala em "empregador". Para quem não tem trabalhadores ao serviço, o art. 555.º do Código do Trabalho dá valores de coima próprios, mas não lemos se há dever de entrega.'),
 ('A inspeção pode pedir documentos que sustentam o relatório?', 'Se for notificado, o empregador tem de os apresentar no prazo e local indicados; a falta é leve (Código do Trabalho, art. 552.º).'),
 ('Posso fazer estes registos por WhatsApp ou Telegram?', 'Sim. Com o Quickler, quem está no local responde por WhatsApp ou Telegram com notas de voz, texto e fotos, e o registo fica pronto em PDF ou Word, no seu próprio formato. O conteúdo continua a ser responsabilidade de quem a lei obriga (a entidade empregadora ou o responsável de segurança).'),
 ('Quanto custa o Quickler?', PRICE),
]

GUIDE = base('relatorio-unico',
 title='Relatório único: quem entrega, o que contém e o prazo | Quickler',
 desc='O relatório único (Lei 105/2009, art. 32.º, e Portaria 55/2010): informação anual do empregador à inspeção do trabalho, prazo de 16 de março a 15 de abril, partilha com trabalhadores e sindicatos, conservação por cinco anos e coimas, com 24 perguntas respondidas com o texto da lei.',
 h1='Relatório único: o que é, quem entrega, quando e o que deve ter à mão antes de 16 de março',
 lede='Todos os anos o empregador tem de prestar informação sobre a atividade social da empresa: remunerações, duração do trabalho, trabalho suplementar, contratação a termo, formação, segurança e saúde no trabalho e quadro de pessoal. O modelo chama-se relatório único e entrega-se por meio informático, de 16 de março a 15 de abril do ano seguinte àquele a que respeita. Este guia explica, com o texto da Lei n.º 105/2009 e da Portaria n.º 55/2010, quem entrega, o que reúne, a quem se dá a conhecer, quanto tempo se guarda e o que custa falhar.',
 take=['Todos os anos o empregador "deve prestar anualmente informação sobre a actividade social da empresa, nomeadamente sobre remunerações, duração do trabalho, trabalho suplementar, contratação a termo, formação profissional, segurança e saúde no trabalho e quadro de pessoal" (Lei 105/2009, art. 32.º, n.º 1). O modelo chama-se relatório único (Portaria 55/2010, art. 2.º, n.º 1).',
  'Entrega-se "por meio informático" (art. 32.º, n.º 2; Portaria, art. 4.º, n.º 1) "durante o período de 16 de Março a 15 de Abril do ano seguinte àquele a que respeita" (Portaria, art. 4.º, n.º 1).',
  'Antes de entregar, é preciso promover o visto da relação nominal dos trabalhadores que fizeram trabalho suplementar no ano anterior (Portaria, art. 3.º; Código do Trabalho, art. 231.º, n.º 7).',
  'Antes do prazo, o empregador dá a conhecer a informação à comissão de trabalhadores (ou, na falta, comissão intersindical ou sindical), que tem 15 dias para pedir correção de irregularidades (Lei 105/2009, art. 32.º, n.º 3). A informação individualizada é dada a conhecer aos trabalhadores em causa, com os mesmos 15 dias (n.º 4).',
  'Guarda-se a informação enviada cinco anos (art. 32.º, n.º 9).',
  'Coimas (art. 32.º, n.º 10): grave se não enviar a informação às entidades do n.º 5; leve se não der conhecimento prévio (n.os 3 e 4) ou não conservar (n.º 9); muito grave, na parte respeitante ao empregador, se não expurgar elementos nominativos da informação dada aos representantes dos empregadores ou dos trabalhadores, salvo a exceção do próprio n.º 8 (n.º 8).'],
 panels=[
  ('Quem é obrigado', P_QUEM),
  ('O que a lei diz que contém', P_CONTEM),
  ('Quando e como se entrega', P_QUANDO),
  ('Documentos a ter prontos (e onde mais já são exigidos)', P_DOCS),
  ('O que a empresa tem de partilhar e com quem', P_PARTILHA),
  ('Coimas', P_COIMAS),
  ('Exemplo prático (exemplo ilustrativo, nosso)', P_EXEMPLO),
  ('Erros frequentes', P_ERROS),
  ('Fontes oficiais', SOURCES),
 ],
 faq=FAQ)

# The problem / How Quickler solves it panels (17 Dec 2026).
from country_guides_solve import solve_panels
GUIDE['problem'], GUIDE['solve'] = solve_panels('pt', **{'pt': 'O que reunir antes de 16 de março', 'p': 'O relatório único entrega-se "por meio informático" "durante o período de 16 de Março a 15 de Abril do ano seguinte àquele a que respeita" (Portaria 55/2010, art. 4.º, n.º 1), com visto prévio da relação nominal de quem fez trabalho suplementar (art. 3.º). A informação vem de muitos lados: remunerações, duração do trabalho, formação, segurança e saúde, quadro de pessoal.', 'st': 'Os documentos do relatório único reunidos durante o ano', 's1': 'Esta página é sobre uma entrega anual, não sobre uma visita, por isso o Check é uma lista de recolha. Crie-o com uma pergunta por documento a ter pronto: relação nominal do trabalho suplementar e visto, informação dada à comissão de trabalhadores ou aos trabalhadores e a data, e as áreas que a página lista.', 's2': 'Envie o Check a quem reúne cada área, repetido nos dias que escolher ao longo do ano.', 's3': 'Responde por mensagem de voz, texto ou foto/ficheiro do documento, pela ordem que quiser.', 's4': 'Cada resposta fica com o documento ou a foto, quem a enviou e quando, e as edições ficam no histórico.', 's5': 'Partilhe o Link sem início de sessão, ou descarregue PDF, Word ou uma folha de cálculo com a lista.', 'nots': 'Não preenche nem entrega o relatório único, não conta o prazo por si e não fala pelas entidades a quem se destina.'})
