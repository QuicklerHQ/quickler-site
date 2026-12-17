# Portuguese law guide (5 Dec 2026), key epi. Generated once from the reviewed note
# areas/website/country-notes/pt-equipamentos-de-protecao-individual-epi.md (gate log pt-equipamentos-de-protecao-individual-epi-gate.md); edit this file, not the note.
# Nothing under "Não confirmado" in the note is stated as fact here. Fines in UC only (UC ruling 5 Dec 2026).
from country_guides_pt_common import base, PRICE, DL164, UCNOTE, LEI102, CT, dr, a

DL348 = dr('legislacao-consolidada/decreto-lei/1993-886137962', 'Decreto-Lei n.º 348/93 (versão consolidada)')
DL348O = dr('detalhe/decreto-lei/348-1993-646298', 'Decreto-Lei n.º 348/93 (ato original)')
P988 = dr('legislacao-consolidada/portaria/1993-172878308', 'Portaria n.º 988/93 (versão consolidada)')
P988O = dr('detalhe/portaria/988-1993-644960', 'Portaria n.º 988/93 (ato original)')
TC964 = a('https://www.tribunalconstitucional.pt/tc/acordaos/20250964.html', 'Acórdão do Tribunal Constitucional n.º 964/2025')

SOURCES = ('<p>Textos oficiais (Diário da República, lidos a 5 de dezembro de 2026): ' + ', '.join([DL348, DL348O, P988, P988O, LEI102, CT, DL164, TC964]) +
 '. O Regulamento (UE) 2016/425 não foi lido. Os anexos I e III da Portaria n.º 988/93 aparecem no Diário da República como "ver documento original" e não foram lidos. '
 'Esta página é uma explicação prática, não aconselhamento jurídico.</p>')

FINES = ('<p>O art. 11.º do texto original atribui a fiscalização ao "Instituto de Desenvolvimento e Inspecção das Condições de Trabalho" (nome do organismo à data). '
 'O Acórdão do Tribunal Constitucional 964/2025 descreve uma coima laboral aplicada pela Autoridade para as Condições do Trabalho (ACT); a orgânica atual não foi lida, por isso não a descrevemos. '
 'O art. 12.º do texto original fixava coimas em escudos; a versão consolidada diz: "Constitui contra-ordenação grave a violação dos artigos 6.º, 9.º e 10.º" (redação do art. 9.º da Lei 113/99, em vigor desde 1999-12-01).</p>'
 '<p>Contraordenação grave: a violação dos arts. 6.º (fornecer, informar, formar), 9.º (informação) e 10.º (consulta). Os arts. 4.º, 5.º e 8.º não estão no art. 12.º: a violação do art. 5.º (EPI desadequado, sem marcação ou incompatível) não tem, no texto lido, classificação própria. '
 'É leitura nossa que o EPI inadequado seja sancionado por via do art. 6.º alínea a) ("Fornecer equipamento de protecção individual e garantir o seu bom funcionamento") ou do art. 15.º n.º 1 da Lei 102/2009 (muito grave, n.º 14); qual se aplica: não foi confirmado.</p>'
 '<p>A Lei 102/2009 aplica o regime geral do Código do Trabalho (arts. 548.º a 566.º; art. 115.º n.º 1).</p>'
 '<p>' + UCNOTE + ' Os limites em UC são os que a lei fixa.</p>'
 '<p><strong>Leve</strong> (CT art. 554.º n.º 2). O DL 348/93 não tem infrações leves; este escalão serve, por exemplo, para não apresentar documentos à inspeção (art. 552.º).</p>'
 '<table><thead><tr><th>Volume de negócios</th><th>Negligência</th><th>Dolo</th></tr></thead><tbody>'
 '<tr><td>menos de 10 000 000 euros</td><td>2 a 5 UC</td><td>6 a 9 UC</td></tr>'
 '<tr><td>10 000 000 euros ou mais</td><td>6 a 9 UC</td><td>10 a 15 UC</td></tr></tbody></table>'
 '<p><strong>Grave</strong> (CT art. 554.º n.º 3)</p>'
 '<table><thead><tr><th>Volume de negócios</th><th>Negligência</th><th>Dolo</th></tr></thead><tbody>'
 '<tr><td>menos de 500 000 euros</td><td>6 a 12 UC</td><td>13 a 26 UC</td></tr>'
 '<tr><td>500 000 a menos de 2 500 000 euros</td><td>7 a 14 UC</td><td>15 a 40 UC</td></tr>'
 '<tr><td>2 500 000 a menos de 5 000 000 euros</td><td>10 a 20 UC</td><td>21 a 45 UC</td></tr>'
 '<tr><td>5 000 000 a menos de 10 000 000 euros</td><td>12 a 25 UC</td><td>26 a 50 UC</td></tr>'
 '<tr><td>10 000 000 euros ou mais</td><td>15 a 40 UC</td><td>55 a 95 UC</td></tr></tbody></table>'
 '<p>O dobro do art. 556.º n.º 1 só abrange as muito graves; não se aplica às graves. Cada trabalhador afetado conta como uma contraordenação, com coima única até ao dobro do máximo concreto (art. 558.º).</p>')

GUIDE = base('equipamentos-de-protecao-individual-epi',
 title='EPI no trabalho: o que o empregador tem de fornecer, explicar e registar (DL 348/93) | Quickler',
 desc='Quando o empregador tem de fornecer EPI, que informação, formação e consulta a lei exige, o que a Portaria 988/93 lista e que coima se arrisca, com 22 perguntas respondidas com o texto da lei.',
 h1='EPI no trabalho: o que o empregador tem de fornecer, explicar e registar',
 lede='O Decreto-Lei n.º 348/93 manda o empregador fornecer o equipamento de proteção individual (EPI), garantir o seu bom funcionamento, informar sobre cada EPI e sobre os riscos que cobre, assegurar a formação sobre a sua utilização e consultar os trabalhadores sobre a escolha. O EPI é a última linha: só entra quando a proteção coletiva e a organização do trabalho não bastam. O decreto-lei não impõe um registo de entrega nem prazos de substituição, mas a prova de que cumpriu é sua. Este guia explica, artigo a artigo, o que dizem o Decreto-Lei n.º 348/93, a Portaria n.º 988/93 e a Lei n.º 102/2009, e que coima grave se arrisca.',
 take=['O empregador <strong>fornece</strong> o EPI e garante o seu bom funcionamento (DL 348/93, art. 6.º alínea a)); o trabalhador não paga. A Lei 102/2009 diz que o empregador "suporta a totalidade dos encargos" com a segurança e saúde, "sem impor aos trabalhadores quaisquer encargos financeiros" (art. 15.º n.º 12).',
  'O EPI é a <strong>última linha</strong>: só quando os riscos "não puderem ser evitados ou suficientemente limitados por meios técnicos de protecção colectiva ou por medidas, métodos ou processos de organização do trabalho" (art. 4.º). A Lei 102/2009 põe a prioridade das medidas de proteção coletiva sobre as individuais entre os princípios de prevenção (art. 15.º n.º 2 alínea j)).',
  'Além de fornecer, o empregador tem de dar informação sobre cada EPI, informar dos riscos contra que protege e assegurar formação sobre a utilização, "organizando, se necessário, exercícios de segurança" (art. 6.º alíneas b), c) e d)), e consultar os trabalhadores sobre a escolha (art. 10.º).',
  'O EPI é de uso pessoal; uso por mais de uma pessoa só em casos justificados e com medidas de higiene (art. 5.º n.os 3 e 4).',
  'Violação dos arts. 6.º, 9.º e 10.º é contraordenação <strong>grave</strong> (art. 12.º na versão consolidada, redação da Lei 113/99). Os valores em escudos do texto original já não vigoram.',
  'O decreto-lei <strong>não</strong> impõe um livro ou um registo de entrega de EPI, nem prazos de substituição. A prova de que cumpriu é sua (ver "Documentar").'],
 panels=[
  ('1. Quem é obrigado e a que se aplica',
   '<p>O art. 2.º diz que o diploma "tem o âmbito de aplicação estabelecido no artigo 2.º do Decreto-Lei n.º 441/91, de 14 de Novembro". O Decreto-Lei 441/91 foi revogado pela Lei 102/2009 (art. 120.º n.º 1 alínea a)). Não encontrámos texto oficial que diga que âmbito vale hoje para o DL 348/93; a Lei 102/2009 aplica-se a todos os ramos de atividade nos setores privado, cooperativo e social, ao trabalhador por conta de outrem e ao empregador e ao trabalhador independente (art. 3.º n.º 1). Na prática, o dever de fornecer EPI aplica-se a quem tenha trabalhadores expostos a riscos que o EPI cubra; o âmbito exato do art. 2.º do DL 348/93 é um ponto por confirmar.</p>'
   '<p><strong>O que é EPI</strong> (art. 3.º n.º 1): "todo o equipamento, bem como qualquer complemento ou acessório, destinado a ser utilizado pelo trabalhador para se proteger dos riscos, para a sua segurança e para a sua saúde".</p>'
   '<p><strong>O que não é EPI para este diploma</strong> (art. 3.º n.º 2): vestuário vulgar de trabalho e uniformes não destinados à proteção da segurança e da saúde; equipamentos de serviços de socorro e salvamento; EPI de militares, polícias e pessoas dos serviços de manutenção da ordem; EPI utilizados nos meios de transporte rodoviários; material de desporto; material de autodefesa ou dissuasão; aparelhos portáteis para deteção e sinalização de riscos e fatores nocivos. Uma bata ou uma t-shirt com o logótipo da empresa não é EPI; uma camisa antichama é.</p>'),
  ('2. Quando o EPI é obrigatório: o princípio do art. 4.º',
   '<p>"Os equipamentos de protecção individual devem ser utilizados quando os riscos existentes não puderem ser evitados ou suficientemente limitados por meios técnicos de protecção colectiva ou por medidas, métodos ou processos de organização do trabalho." Ou seja: primeiro avalia-se o risco e tenta-se eliminar ou reduzir na origem; o que sobra é coberto por EPI.</p>'
   '<p>A avaliação de riscos é do art. 15.º da Lei 102/2009 (n.os 2 e 3: as medidas de prevenção "devem ser antecedidas e corresponder ao resultado das avaliações dos riscos"). A Portaria 988/93 diz, no ponto 1.º, que "na avaliação das situações de risco com vista à escolha do equipamento de protecção individual adequado seguir-se-á o esquema constante do anexo I", no ponto 2.º que se terão em conta as atividades e setores do anexo III e no ponto 3.º que, na escolha, se terá em conta a lista do anexo II.</p>'),
  ('3. Requisitos do EPI (art. 5.º)',
   '<p>Todo o EPI deve (n.º 1): estar conforme com as normas aplicáveis à sua conceção e fabrico em matéria de segurança e saúde; ser adequado aos riscos e às condições do local, "sem implicar por si próprio um aumento de risco"; atender às exigências ergonómicas e de saúde do trabalhador; ser adequado ao seu utilizador.</p>'
   '<p>Outros pontos: EPI usados em simultâneo têm de ser compatíveis e manter a eficácia (n.º 2); o EPI é de uso pessoal (n.º 3); uso por vários trabalhadores só em casos devidamente justificados e com medidas de higiene (n.º 4); as condições de utilização, nomeadamente a duração, "são determinadas em função da gravidade do risco, da frequência da exposição ao mesmo e das características do posto de trabalho" (n.º 5); uso de acordo com as instruções do fabricante (n.º 6). O diploma não fixa prazos de validade nem de substituição: remete para essas condições e para as instruções do fabricante.</p>'),
  ('4. O que o empregador tem de fazer (art. 6.º) e o que o trabalhador tem de fazer (art. 8.º)',
   '<table><thead><tr><th>Empregador (art. 6.º)</th><th>Trabalhador (art. 8.º)</th></tr></thead><tbody>'
   '<tr><td>a) fornecer equipamento de proteção individual e garantir o seu bom funcionamento</td><td>a) utilizar corretamente o EPI de acordo com as instruções</td></tr>'
   '<tr><td>b) fornecer e manter disponível nos locais de trabalho informação adequada sobre cada EPI</td><td>b) conservar e manter em bom estado o equipamento que lhe for distribuído</td></tr>'
   '<tr><td>c) informar os trabalhadores dos riscos contra os quais o EPI os visa proteger</td><td>c) participar de imediato todas as avarias ou deficiências de que tenha conhecimento</td></tr>'
   '<tr><td>d) assegurar a formação sobre a utilização dos EPI, organizando, se necessário, exercícios de segurança</td><td></td></tr></tbody></table>'
   '<p>O art. 9.º manda que os trabalhadores e os seus representantes disponham de informação sobre todas as medidas a tomar relativas à segurança e saúde na utilização de EPI; o art. 10.º que sejam consultados "sobre a escolha do equipamento de protecção individual".</p>'),
  ('5. O que a Portaria 988/93 acrescenta',
   '<p>A portaria cumpre o art. 7.º do decreto-lei (descrição técnica do EPI e das atividades para que pode ser necessário). Na versão consolidada em vigor:</p>'
   '<ul><li><strong>Anexo I</strong>: riscos relacionados com as partes do corpo a proteger. Diz que "a avaliação dos riscos determinará a necessidade de utilização de EPI e as suas características". O quadro está em imagem e não foi lido.</li>'
   '<li><strong>Anexo II</strong>: lista não exaustiva dos tipos de EPI por risco: proteção da cabeça; dos ouvidos (abafadores, tampões); dos olhos e da face; respiratória (filtrantes, isolantes, autossalvamento, mergulho); das mãos e braços; dos pés e pernas e antiderrapante; da pele (cremes protetores); do corpo (proteção contra quedas em altura, vestuário de proteção, coletes salva-vidas, EPI para sinalização visual da presença do utilizador).</li>'
   '<li><strong>Anexo III</strong>: lista não exaustiva de atividades e setores para os quais pode ser necessário EPI, agrupada em riscos físicos, químicos (incluindo nanomateriais), agentes biológicos e outros riscos. O conteúdo está em quadro e não foi lido.</li></ul>'
   '<p>Duas notas do anexo II: (1) os cremes protetores "são considerados EPI" pelo art. 3.º n.º 1 do DL 348/93 em certas circunstâncias, mas "não são considerados EPI de acordo com a definição do artigo 3.º, n.º 1, do Regulamento (UE) 2016/425"; (2) a lista é "não exaustiva": a ausência de um item não dispensa de avaliar (leitura nossa).</p>'),
  ('6. Documentar: o que o decreto-lei exige e o que não exige',
   '<p>O DL 348/93 <strong>não</strong> manda manter um registo de entrega de EPI, uma ficha por trabalhador, uma assinatura de receção nem um prazo de conservação. O que existe de escrito:</p>'
   '<ul><li>A avaliação de riscos (que fundamenta o EPI) integra os arquivos de SST do art. 46.º n.º 1 alínea a) da Lei 102/2009, conservados pelo menos 40 anos após terminar a exposição (n.º 3). Violação é grave (n.º 6).</li>'
   '<li>O serviço de SST deve "supervisionar o aprovisionamento, a validade e a conservação dos equipamentos de proteção individual" (Lei 102/2009, art. 73.º-B n.º 1 alínea f)).</li>'
   '<li>A informação e a formação sobre o EPI devem poder ser provadas: o art. 6.º alíneas b) a d) impõe o dever; a forma da prova não está escrita.</li></ul>'
   '<p>Um registo de entrega (quem, que EPI, que data, qual a ficha técnica do fabricante, quem explicou como se usa, com assinatura) é a prova prática de que cumpriu o art. 6.º; é boa prática nossa, não obrigação escrita. Uma ficha por trabalhador com data de entrega, de substituição e de formação permite responder a uma inspeção sem reconstruir de memória.</p>'),
  ('7. Fiscalização e coimas', FINES),
  ('8. Exemplo prático (exemplo ilustrativo, nosso)',
   '<p>Empresa de exemplo "Limpezas Costa, Lda.": 25 trabalhadores, volume de negócios de 480 000 euros no ano passado; limpeza de escritórios e de uma cozinha industrial com produtos de limpeza concentrados.</p>'
   '<ol><li>A avaliação de riscos conclui que, mesmo com diluição automática, resta o risco de salpicos de produto concentrado nos olhos e nas mãos ao encher os depósitos. Medida coletiva: dosagem fechada. Risco restante: EPI (art. 4.º).</li>'
   '<li>Escolha: luvas de proteção química e óculos de proteção, compatíveis entre si (art. 5.º n.º 2), segundo a ficha técnica do fabricante (art. 5.º n.º 6). A empresa consulta as trabalhadoras sobre o modelo de luva (art. 10.º) e regista a consulta.</li>'
   '<li>Entrega: cada trabalhadora recebe luvas e óculos pessoais, sem custo (art. 6.º a); Lei 102/2009 art. 15.º n.º 12), e assina a ficha com a data (boa prática nossa).</li>'
   '<li>Informação e formação: a chefe de equipa explica contra que riscos protegem, como colocar e retirar, quando substituir e a quem participar uma avaria (art. 6.º alíneas b), c) e d); art. 8.º c)).</li>'
   '<li>Em inspeção, a empresa mostra avaliação de riscos, ficha técnica, ficha de entrega, folha de presenças da formação e ata da consulta.</li>'
   '<li>Se não tivesse fornecido luvas: grave (art. 12.º). Para 480 000 euros de volume de negócios, por negligência, 6 a 12 UC por trabalhadora afetada, com teto do art. 558.º n.º 3.</li></ol>'
   '<p>A empresa, os nomes e os números do exemplo são inventados por nós. O exemplo não prova que uma inspeção peça exatamente estes documentos, que a coima seja aplicada no valor mínimo ou máximo, nem que o EPI escolhido sirva em outra empresa: depende da avaliação de riscos de cada uma.</p>'),
  ('9. Erros frequentes',
   '<ul><li>Fornecer EPI sem avaliação de riscos que o justifique, ou saltar as medidas coletivas (art. 4.º).</li>'
   '<li>Comprar o EPI mais barato sem ver se serve ao utilizador e é compatível com outros EPI em uso (art. 5.º n.os 1 d) e 2).</li>'
   '<li>Pedir ao trabalhador que compre o seu calçado ou que o EPI saia do vencimento (Lei 102/2009, art. 15.º n.º 12).</li>'
   '<li>Entregar o EPI sem explicar o risco e o uso (art. 6.º c) e d)).</li>'
   '<li>Esquecer que uniformes não são EPI (art. 3.º n.º 2 a)).</li>'
   '<li>Passar o mesmo EPI de mão em mão sem higiene (art. 5.º n.º 4).</li></ul>'),
  ('Fontes oficiais', SOURCES),
 ],
 faq=[
  ('Quem paga o EPI?', 'O empregador. O art. 6.º alínea a) do DL 348/93 manda fornecê-lo e a Lei 102/2009 (art. 15.º n.º 12) proíbe impor encargos financeiros aos trabalhadores com a segurança e saúde.'),
  ('Sempre que há risco tenho de dar EPI?', 'Não. O EPI usa-se quando o risco não puder ser evitado ou suficientemente limitado por proteção coletiva ou por organização do trabalho (art. 4.º).'),
  ('O que conta como EPI?', 'Todo o equipamento, complemento ou acessório destinado a proteger o trabalhador (art. 3.º n.º 1). Ficam de fora, entre outros, o vestuário vulgar e uniformes sem função de proteção (art. 3.º n.º 2 a)).'),
  ('Que EPI a lei lista?', 'O anexo II da Portaria 988/93 (versão de 2021): proteção da cabeça, ouvidos, olhos e face, vias respiratórias, mãos e braços, pés e pernas, pele, corpo (inclui quedas em altura, vestuário, coletes salva-vidas, sinalização visual). É lista não exaustiva.'),
  ('Tenho de ter um registo de entrega?', 'O decreto-lei não o exige. É a forma prática de provar o art. 6.º; a obrigação escrita é fornecer, informar e formar.'),
  ('Tenho de formar os trabalhadores no uso do EPI?', 'Sim: "assegurar a formação sobre a utilização dos equipamentos de protecção individual, organizando, se necessário, exercícios de segurança" (art. 6.º d)). Violação: grave (art. 12.º).'),
  ('E consultar os trabalhadores?', 'Sim, sobre a escolha do EPI (art. 10.º). Violação: grave.'),
  ('O EPI pode ser partilhado?', 'É de uso pessoal; em casos devidamente justificados pode ser usado por mais de um trabalhador com medidas apropriadas de higiene e saúde (art. 5.º n.os 3 e 4).'),
  ('De quanto em quanto tempo se substitui?', 'O diploma não fixa. As condições de utilização, "nomeadamente no que se refere à sua duração", dependem da gravidade do risco, da frequência da exposição e das características do posto (art. 5.º n.º 5); usa-se de acordo com as instruções do fabricante (n.º 6).'),
  ('O trabalhador é obrigado a usar?', 'O art. 8.º obriga o trabalhador a utilizar corretamente o EPI, conservá-lo e participar avarias. As consequências disciplinares do incumprimento (Código do Trabalho) não foram lidas para este guia.'),
  ('Os uniformes com logótipo são EPI?', 'Não, se não se destinarem a proteger a segurança e a saúde (art. 3.º n.º 2 a)). Calçado de segurança, luvas de proteção ou vestuário de alta visibilidade são EPI (anexo II).'),
  ('O EPI tem de ter marcação CE?', 'O art. 5.º n.º 1 a) exige conformidade "com as normas aplicáveis à sua concepção e fabrico em matéria de segurança e saúde". O Regulamento (UE) 2016/425 não foi lido; não afirmamos o que impõe.'),
  ('Quem escolhe o EPI?', 'O empregador, com consulta aos trabalhadores e seus representantes (art. 10.º), com base na avaliação de riscos (Portaria 988/93, pontos 1.º a 3.º) e no serviço de SST, que supervisiona o aprovisionamento, a validade e a conservação (Lei 102/2009, art. 73.º-B n.º 1 f)).'),
  ('Que coima arrisco por não fornecer EPI?', 'Contraordenação grave (art. 12.º). Para menos de 500 000 euros de volume de negócios, por negligência, 6 a 12 UC; por dolo, 13 a 26 UC. Ver tabela na secção 7.'),
  ('A coima é por trabalhador?', 'O número de contraordenações corresponde ao número de trabalhadores concretamente afetados, com coima única até ao dobro do máximo concreto (CT art. 558.º).'),
  ('Os valores em escudos do art. 12.º ainda valem?', 'Não: a versão consolidada do Diário da República mostra o art. 12.º alterado pela Lei 113/99, que passou a classificar a violação dos arts. 6.º, 9.º e 10.º como grave.'),
  ('Quanto tempo guardo as fichas?', 'Para o EPI em si não há prazo escrito. A avaliação de riscos conserva-se pelo menos 40 anos após o fim da exposição (Lei 102/2009 art. 46.º n.os 1 a) e 3).'),
  ('Trabalhadores temporários ou de empresas contratadas: quem fornece EPI?', 'Não obstante a responsabilidade de cada empregador, a segurança e a saúde de todos esses trabalhadores devem ser asseguradas pela empresa utilizadora (trabalho temporário), pela cessionária (cedência ocasional), pela empresa em cujas instalações se presta o serviço ou, nos restantes casos, pela adjudicatária (Lei 102/2009 art. 16.º n.º 2; violação muito grave, n.º 4). Quem compra o EPI nestes casos: o texto não diz. O DL 348/93 não trata o assunto.'),
  ('Um trabalhador independente tem de ter EPI?', 'O DL 348/93 nada diz sobre trabalhadores independentes no articulado lido. A Lei 102/2009 equipara o trabalhador independente a empregador para efeitos do art. 15.º (n.º 13).'),
  ('A Portaria 988/93 mudou?', 'Sim: a Portaria 208/2021, de 15 de outubro, alterou os anexos I, II e III a partir de 14 de novembro de 2021 (transpõe a Diretiva (UE) 2019/1832). O texto original de 1993 já não é a versão em vigor.'),
  ('Cremes de proteção da pele contam?', 'Segundo a nota do anexo II, em certas circunstâncias são considerados EPI pelo DL 348/93 (como «complementar ou acessório», na redação da nota), mas não pelo Regulamento (UE) 2016/425.'),
  ('Quem fiscaliza?', 'O art. 11.º refere o Instituto de Desenvolvimento e Inspecção das Condições de Trabalho (texto em vigor, nunca atualizado). O Acórdão do TC 964/2025 descreve a ACT a aplicar uma coima laboral.'),
  ('Posso fazer estes registos por WhatsApp ou Telegram?', 'Sim. Com o Quickler, quem está no local responde por WhatsApp ou Telegram com notas de voz, texto e fotos, e o registo fica pronto em PDF ou Word, no seu próprio formato. O conteúdo continua a ser responsabilidade de quem a lei obriga (a entidade empregadora ou o responsável de segurança).'),
  ('Quanto custa o Quickler?', PRICE),
 ])

# The problem / How Quickler solves it panels (17 Dec 2026).
from country_guides_solve import solve_panels
GUIDE['problem'], GUIDE['solve'] = solve_panels('pt', **{'pt': 'Mostrar que forneceu e explicou o EPI cabe-lhe a si', 'p': 'O empregador fornece o EPI e garante o seu bom funcionamento (DL 348/93, art. 6.º, alínea a)), dá informação sobre cada EPI e assegura formação sobre a utilização (alíneas b), c) e d)). O decreto-lei não impõe um livro ou registo de entrega, por isso cabe-lhe a si poder mostrar que cumpriu. Entregas, explicações e substituições ficam facilmente em folhas soltas.', 'st': 'A entrega e a formação de cada EPI, com data e foto', 's1': 'Crie um Check a partir da sua folha de entrega de EPI, se tiver uma. Perguntas: trabalhador, tipo de EPI e o risco contra que protege, data da entrega, se foram dadas informação e formação sobre a utilização, estado do EPI (bom ou mau) e se é de uso pessoal.', 's2': 'Envie o Check ao responsável de cada equipa ou local, agora ou repetido nos dias que escolher.', 's3': 'Responde por mensagem de voz, texto e fotos do EPI entregue e do estado em que está.', 's4': 'Cada resposta fica com a sua foto, quem a enviou e quando. Um «mau» em «estado do EPI» pode entrar na Lista a fazer como Falha, se a sua regra o disser.', 's5': 'Partilhe o Link sem início de sessão, descarregue PDF ou Word, ou uma folha de cálculo com as entregas.', 'nots': 'Não escolhe o EPI, não decide se o risco o justifica e não fala pela ACT.'})
