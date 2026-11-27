import re, pathlib
p = pathlib.Path('src/App.tsx'); s = p.read_text()
before = len(s)

s2 = re.sub(r"(\n[^\n]*premium\.css[^\n]*)", r'\1\nimport "./fix.css";', s, count=1)
print("import:", "OK" if s2 != s else "FAIL"); s = s2

for lab, href in [("Terms of Service","/terms"),("Privacy Policy","/privacy"),
                  ("Contact","#contact-section"),("About","#about-section")]:
    s2 = re.sub(r'(label: ["\']' + lab + r'["\'],\s*href:\s*)["\']#["\']', r'\1"' + href + '"', s, count=1)
    print("footer", lab, ":", "OK" if s2 != s else "FAIL"); s = s2

for e in ["🎮","🛠️","🎬","💎","⚡","🏆"]:
    s2 = s.replace(e, "")
    if s2 != s: print("emoji", e, ": OK"); s = s2

for slug, lab in [("about-section","About"),("contact-section","Contact")]:
    pat = (r'<button([^<]*?)onClick=\{\(\)\s*=>\s*(?:scrollTo|scrollToSection)\(["\']' + slug +
           r'["\']\)\}([^<]*?)>\s*' + lab + r'\s*</button>')
    s2 = re.sub(pat, lambda m, slug=slug, lab=lab: '<a href="#'+slug+'"'+m.group(1)+
                'onClick={() => scrollTo("'+slug+'")}'+m.group(2)+'>'+lab+'</a>', s)
    print("nav", lab, ":", "OK" if s2 != s else "FAIL"); s = s2

p.write_text(s)
print("size", before, "->", len(s))
