# Shared parts of the Portuguese law guides (5 Dec 2026). Each guide: scripts/country_guides_pt_<key>.py exposing GUIDE.
# Reviewed source notes: areas/website/country-notes/pt-*.md, change log pt-l1-review.md. Links on /pt/ pages stay inside /pt/
# (official sources outside quickler.co, such as diariodarepublica.pt, are fine).
from country_guides_texts import ul, p, a
def il(href, label): return f'<a href="{href}">{label}</a>'  # internal link, no rel

DR = 'https://diariodarepublica.pt/dr/'
def dr(path, label): return a(DR + path, label)
# Official consolidated texts (diariodarepublica.pt), read 5 Dec 2026.
LEI102 = dr('legislacao-consolidada/lei/2009-56365341', 'Lei n.º 102/2009 (versão consolidada)')
CT = dr('legislacao-consolidada/lei/2009-34546475', 'Código do Trabalho (versão consolidada)')
DL50 = dr('detalhe/decreto-lei/50-2005-584397', 'Decreto-Lei n.º 50/2005')
DL273 = dr('detalhe/decreto-lei/273-2003-466181', 'Decreto-Lei n.º 273/2003')
DL220 = dr('legislacao-consolidada/decreto-lei/2008-72828985', 'Decreto-Lei n.º 220/2008 (versão consolidada)')
RJCE = dr('detalhe/decreto-lei/9-2021-155732595', 'Decreto-Lei n.º 9/2021 (Regime Jurídico das Contraordenações Económicas)')
RTSCIE = dr('legislacao-consolidada/portaria/2008-135056016', 'Portaria n.º 1532/2008 (versão consolidada)')
DL164 = dr('detalhe/decreto-lei/164-2026-1154555254', 'Decreto-Lei n.º 164/2026 (revoga a atualização automática da UC)')  # 5 Dec 2026
# The one UC sentence every page with UC fines carries (Philip's ruling 5 Dec 2026): fines in UC only, no euro amount for a UC fine.
UCNOTE = 'As coimas indicam-se em UC: o Decreto-Lei n.º 164/2026 revogou a atualização automática da UC e, desde 1.12.2026, não encontrámos diploma que fixe o valor da UC em euros.'
# Batch 2 (read 5 Dec 2026).
DL96 = dr('legislacao-consolidada/decreto-lei/2017-107989053', 'Decreto-Lei n.º 96/2017 (versão consolidada)')
LEI52 = dr('legislacao-consolidada/lei/2018-116125843', 'Lei n.º 52/2018 (versão consolidada)')
P25 = dr('legislacao-consolidada/portaria/2021-158240102', 'Portaria n.º 25/2021 (versão consolidada)')
D1547 = dr('detalhe/despacho/1547-2022-178809170', 'Despacho n.º 1547/2022')
LEI98 = dr('legislacao-consolidada/lei/2009-58661980', 'Lei n.º 98/2009 (versão consolidada)')
P71 = dr('detalhe/portaria/71-2015-66702118', 'Portaria n.º 71/2015 (modelo de ficha de aptidão)')
DL113 = dr('legislacao-consolidada/decreto-lei/2006-157237016', 'Decreto-Lei n.º 113/2006 (versão consolidada)')
REG852 = a('https://eur-lex.europa.eu/legal-content/PT/TXT/?uri=CELEX%3A02004R0852-20210324', 'Regulamento (CE) n.º 852/2004 (versão consolidada, EUR-Lex)')

# Every Portuguese law guide (slug -> link text). Cross-links use these only.
GUIDES = {
 'avaliacao-de-riscos': 'Avaliação de riscos profissionais (Lei n.º 102/2009)',
 'formacao-sst-trabalhadores': 'Formação e informação em segurança e saúde no trabalho',
 'seguranca-contra-incendio-scie': 'Segurança contra incêndio em edifícios (SCIE): medidas de autoproteção e registos',
 'equipamentos-de-trabalho-verificacoes': 'Equipamentos de trabalho: verificações e relatórios (Decreto-Lei n.º 50/2005)',
 'estaleiros-plano-seguranca-saude': 'Estaleiros temporários ou móveis: plano de segurança e saúde (Decreto-Lei n.º 273/2003)',
 'exames-de-saude-ocupacional': 'Exames de saúde no trabalho: admissão, periódicos, ocasionais e ficha de aptidão',
 'inspecao-instalacoes-eletricas': 'Instalações elétricas de serviço particular: inspeção e técnico responsável (Decreto-Lei n.º 96/2017)',
 'legionela-lei-52-2018': 'Legionela: prevenção e controlo (Lei n.º 52/2018)',
 'acidentes-de-trabalho-comunicacao-e-seguro': 'Acidentes de trabalho: comunicações, prazos e seguro obrigatório (Lei n.º 98/2009)',
 'haccp-higiene-alimentar': 'HACCP e higiene dos géneros alimentícios (Regulamento (CE) n.º 852/2004)',
 'ruido-no-trabalho-dl-182-2006': 'Ruído no trabalho: medições, protetores auditivos e audiometrias (Decreto-Lei n.º 182/2006)',
 'equipamentos-de-protecao-individual-epi': 'Equipamentos de proteção individual (EPI): fornecimento, formação e registo (Decreto-Lei n.º 348/93)',
 'movimentacao-manual-de-cargas': 'Movimentação manual de cargas: avaliação do risco, medidas e formação (Decreto-Lei n.º 330/93)',
 'registo-tempos-de-trabalho': 'Registo dos tempos de trabalho e isenção de horário (Código do Trabalho, art. 202.º)',
 'relatorio-unico': 'Relatório único: quem entrega, o que contém e prazo (Lei n.º 105/2009)',
 'agentes-quimicos-dl-24-2012': 'Agentes químicos no trabalho: avaliação e deveres do empregador (Decreto-Lei n.º 24/2012)',
 'coimas-laborais-contraordenacoes': 'Coimas laborais: contraordenações leves, graves e muito graves (Código do Trabalho)',
 'inspecao-periodica-veiculos': 'Inspeção periódica de veículos: prazos e obrigações (Decreto-Lei n.º 144/2012)',
 'elevadores-manutencao-inspecao': 'Elevadores: manutenção e inspeção periódica (Decreto-Lei n.º 320/2002)',
}
def gl(slug, label=None): return il(f'/pt/{slug}/', label or GUIDES[slug])

PRICE = '14 dias grátis sem cartão, depois [[price:month]] por número de telefone, por mês, ou [[price:year]] por ano, adiantados (2 meses grátis). Sem contrato.'

def more(me):
    items = [il('/pt/', 'Voltar à página inicial do Quickler'), il('/pt/guias/', 'Todos os guias em português')]
    items += [gl(s) for s in GUIDES if s != me]
    return '<p>Mais em português:</p>' + ul(items)

def base(slug, **kw):
    d = dict(slug=slug, locale='pt_PT', htmllang='pt', home='/pt/', homeLabel='Voltar à página inicial do Quickler',
        tg='/pt/telegram/', tgLabel='WhatsApp ou Telegram', day='Atualizado a 5 de dezembro de 2026', eyebrow='Guia · Segurança e saúde no trabalho',
        inshort='Em resumo', guide='O guia completo', faqlabel='Perguntas frequentes', ledeQ='A resposta',
        introQ='Sobre esta página', takeQ='O que deve fazer', modified='2026-12-05', published='2026-12-05')
    d['more'] = more(slug); d.update(kw); return d
