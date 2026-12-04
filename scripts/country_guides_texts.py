# Country guide pages (pilot, 4 Dec 2026). Law claims only as read on the official pages; see areas/website/COUNTRY-GUIDES-RESEARCH.md.
def ul(items): return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
def p(*ps): return ''.join(f'<p>{x}</p>' for x in ps)
def a(href, label): return f'<a href="{href}" rel="noopener">{label}</a>'

G = {}  # fr, de, pt drafts are kept out of main until they are finished (4 Dec 2026)
