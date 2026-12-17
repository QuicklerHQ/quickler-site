# "The problem" and "How Quickler solves it" panels for the Portuguese and Dutch law guides (17 Dec 2026).
# Same shape as the English guides: fixed sentences stay the same in meaning, steps 1 and 4 are written per guide.
T = {
 'pt': dict(
  eyebrows=('O problema', 'Como o Quickler resolve'),
  heads=('Configure o Check uma vez.', 'Envie-o à pessoa certa.', 'A pessoa no local responde no WhatsApp ou no Telegram.', 'O Registo guarda as respostas.', 'Entregue.'),
  chase='Quem não respondeu é lembrado no WhatsApp, e os seus gestores recebem um email quando o lembrete sai.',
  done='Depois de cada mensagem, o Quickler mostra o que a pessoa ainda não mencionou. Nada é arquivado até ela dizer que terminou.',
  saves='O que o Quickler poupa é a redação. Um cliente mediu a sua: depois de uma visita, passou de 1 a 2 horas à secretária para 12 a 22 minutos a rever e enviar. O Quickler regista o que a sua equipa lhe diz.'),
 'nl': dict(
  eyebrows=('Het probleem', 'Hoe Quickler het oplost'),
  heads=('Bouw de Check één keer.', 'Stuur hem naar de juiste persoon.', 'De persoon op de klus antwoordt in WhatsApp of Telegram.', 'De Registratie bewaart de antwoorden.', 'Lever het af.'),
  chase='Wie niet heeft geantwoord, krijgt een herinnering via WhatsApp, en uw managers krijgen een e-mail wanneer de herinnering uitgaat.',
  done='Na elk bericht laat Quickler zien wat de persoon nog niet heeft genoemd. Er wordt niets opgeslagen voordat de persoon klaar zegt.',
  saves='Wat Quickler bespaart is het uitwerken. Een klant mat het zelf: na een bezoek ging het van 1 tot 2 uur achter het bureau naar 12 tot 22 minuten om na te lezen en te versturen. Quickler legt vast wat uw team het vertelt.'),
}
def solve_panels(lang, pt, p, st, s1, s2, s3, s4, s5, nots):
    t = T[lang]
    steps = [s1, s2 + ' ' + t['chase'], s3 + ' ' + t['done'], s4, s5]
    ol = '<ol>' + ''.join(f'<li><strong>{h}</strong> {s}</li>' for h, s in zip(t['heads'], steps)) + '</ol>'
    return ({'eyebrow': t['eyebrows'][0], 'heading': pt, 'html': f'<p>{p}</p>'},
            {'eyebrow': t['eyebrows'][1], 'heading': st, 'html': ol + f'<p>{t["saves"]} {nots}</p>'})
