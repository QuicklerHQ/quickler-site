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

# Every Portuguese law guide (slug -> link text). Cross-links use these only.
GUIDES = {
 'avaliacao-de-riscos': 'Avaliação de riscos profissionais (Lei n.º 102/2009)',
 'formacao-sst-trabalhadores': 'Formação e informação em segurança e saúde no trabalho',
 'seguranca-contra-incendio-scie': 'Segurança contra incêndio em edifícios (SCIE): medidas de autoproteção e registos',
 'equipamentos-de-trabalho-verificacoes': 'Equipamentos de trabalho: verificações e relatórios (Decreto-Lei n.º 50/2005)',
 'estaleiros-plano-seguranca-saude': 'Estaleiros temporários ou móveis: plano de segurança e saúde (Decreto-Lei n.º 273/2003)',
}
def gl(slug, label=None): return il(f'/pt/{slug}/', label or GUIDES[slug])

PRICE = '14 dias grátis sem cartão, depois £75 por número de telefone, por mês, ou £750 por ano, adiantados (2 meses grátis). Sem contrato.'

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
