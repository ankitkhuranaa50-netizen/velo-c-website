import pathlib, re
p = pathlib.Path('src/App.tsx')
lines = p.read_text().split('\n')

idx = next((i for i, l in enumerate(lines) if 'premium.css' in l), None)
if idx is not None and not any('fix.css' in l for l in lines):
    lines.insert(idx + 1, 'import "./fix.css";')
    print("import: OK at line", idx + 2)
else:
    print("import: SKIP/FAIL idx=", idx)

targets = {"Terms of Service": "/terms", "Privacy Policy": "/privacy",
           "Contact": "#contact-section", "About": "#about-section"}
for i, l in enumerate(lines):
    if 'label:' not in l or 'href' not in l:
        continue
    for lab, href in targets.items():
        if lab in l:
            new = re.sub(r'(href:\s*)["\']#[^"\']*["\']', r'\1"' + href + '"', l)
            if new != l:
                lines[i] = new
                print("footer", lab, ": OK")
            break

for i, l in enumerate(lines):
    if any(e in l for e in ["🎮","🛠️","🎬","💎","⚡","🏆"]):
        for e in ["🎮","🛠️","🎬","💎","⚡","🏆"]:
            l = l.replace(e, "")
        lines[i] = l

p.write_text('\n'.join(lines))
