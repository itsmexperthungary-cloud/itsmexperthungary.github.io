import re, sys, json
SRC='/home/claude/landing/project'
BOOK='https://calendar.app.google/9Fz2vN4D3CzNBWpR8'
H2="margin: 0; font-family: 'Plus Jakarta Sans', sans-serif; font-size: 24px; font-weight: 700; line-height: 1.25; color: #1B2A47"
P="margin: 0; font-size: 17px; line-height: 1.7; color: #444650"
LI="font-size: 17px; line-height: 1.65; color: #444650; padding-left: 4px"

def page(base_file, out_file, twin_file, main_file, L):
    s=open(f'{SRC}/{base_file}').read()
    head, rest = s.split('<x-dc>',1)
    head = re.sub(r'<title>.*?</title>', f'<title>{L["title_tag"]}</title>', head)
    body, tail = rest.split('</x-dc>',1)
    helmet = re.search(r'<helmet>.*?</helmet>', body, re.S).group(0)
    header = re.search(r'<header .*?</header>', body, re.S).group(0)
    footer = re.search(r'<footer .*?</footer>', body, re.S).group(0)
    header = header.replace('href="#book"', f'href="{main_file}#contact"')
    header = re.sub(r'href="HealthCheck(-HU)?\.dc\.html"', f'href="{twin_file}"', header)
    steps=''.join(f'<li style="{LI}">{x}</li>\n' for x in L['steps'])
    learn=''.join(f'<li style="{LI}">{x}</li>\n' for x in L['learn'])
    tags=''.join(f'<span style="padding: 6px 12px; border-radius: 999px; background: #F5F0EB; font-size: 14px; font-weight: 500; color: #1B2A47">{t}</span>' for t in L['tags'])
    def sec(h, inner): return f'<div style="display: flex; flex-direction: column; gap: 12px">\n<h2 style="{H2}">{h}</h2>\n{inner}</div>\n'
    content=f'''<main style="background: #FFFFFF">
<article style="max-width: 820px; margin: 0 auto; padding: 72px 32px 96px; display: flex; flex-direction: column; gap: 40px">
<div style="display: flex; flex-direction: column; gap: 16px">
<p style="margin: 0; font-size: 14px; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; color: #8E2F3C">{L["eyebrow"]}</p>
<h1 style="margin: 0; font-family: 'Plus Jakarta Sans', sans-serif; font-weight: 800; font-size: clamp(32px, 4vw, 46px); line-height: 1.12; letter-spacing: -0.02em; color: #1B2A47; text-wrap: balance">{L["h1"]}</h1>
<div style="display: flex; flex-wrap: wrap; gap: 8px; padding-top: 4px">{tags}</div>
</div>
{sec(L["h_context"], f'<p style="{P}">{L["context"]}</p>\n')}
{sec(L["h_challenge"], f'<p style="{P}">{L["challenge"]}<a href="#ref-1" style="text-decoration: none; font-weight: 600"><sup>1</sup></a></p>\n')}
{sec(L["h_did"], f'<p style="{P}">{L["did_intro"]}</p>\n<ol style="margin: 0; padding-left: 24px; display: flex; flex-direction: column; gap: 12px">\n{steps}</ol>\n')}
{sec(L["h_outcome"], f'<p style="{P}">{L["outcome"]}</p>\n')}
{sec(L["h_learn"], f'<ul style="margin: 0; padding-left: 24px; display: flex; flex-direction: column; gap: 10px">\n{learn}</ul>\n')}
<div style="margin-top: 8px; padding: 32px; border-radius: 16px; background: #F5F0EB; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 20px">
<p style="margin: 0; font-family: 'Plus Jakarta Sans', sans-serif; font-size: 22px; font-weight: 700; color: #1B2A47">{L["cta_q"]}</p>
<a href="{BOOK}" target="_blank" rel="noopener" style="display: inline-flex; align-items: center; min-height: 52px; padding: 0 28px; border-radius: 8px; background: {{{{accent}}}}; color: #FFFFFF; text-decoration: none; font-weight: 600; font-size: 16px">{L["cta_btn"]}</a>
</div>
<p id="ref-1" style="margin: 0; padding-top: 20px; border-top: 1px solid #E7DFD7; font-size: 14px; line-height: 1.6; color: #66615C"><sup>1</sup> {L["footnote"]}</p>
</article>
</main>
'''
    root = re.search(r'<div style="font-family: Inter[^"]*">', body).group(0)
    new_body = f'\n{helmet}\n{root}\n\n{header}\n\n{content}\n{footer}\n\n</div>\n'
    out = head + '<x-dc>' + new_body + '</x-dc>' + tail.replace('"$preview":{"width":1440,"height":3400}','"$preview":{"width":1440,"height":2600}')
    open(f'{SRC}/{out_file}','w').write(out)

EN=json.load(open('/home/claude/build/cases/qg_en.json')); HU=json.load(open('/home/claude/build/cases/qg_hu.json'))
page('HealthCheck.dc.html','CaseQualityGate.dc.html','CaseQualityGate-HU.dc.html','Main.dc.html',EN)
page('HealthCheck-HU.dc.html','CaseQualityGate-HU.dc.html','CaseQualityGate.dc.html','Main-HU.dc.html',HU)
print('ok')
