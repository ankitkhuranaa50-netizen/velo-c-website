import re, pathlib
p = pathlib.Path("src/App.tsx"); s = p.read_text(); log = []

for e in ["🎮","🛠️","🎬","💎","⚡","🏆"]:
    s2 = s.replace(e, "")
    log.append((("OK" if s2 != s else "SKIP"), "emoji " + e)); s = s2

s2 = re.sub(r'(\nimport [^\n]*premium\.css[^\n]*)', r'\1\nimport "./fix.css";', s, count=1)
log.append((("OK" if s2 != s else "FAIL"), "fix.css import")); s = s2

for slug, lab in [("about-section","About"), ("contact-section","Contact")]:
    pat = (r'<button[^>]*onClick=\{\(\)\s*=>\s*scrollTo\("' + slug +
           r'"\)\}[^>]*?className="([^"]*)"[^>]*>\s*' + lab + r'\s*</button>')
    s2 = re.sub(pat, r'<a href="#' + slug + r'" className="\1">' + lab + '</a>', s)
    log.append((("OK" if s2 != s else "FAIL"), "nav " + lab)); s = s2

p.write_text(s)
for a, b in log: print(f"{a:5} {b}")
