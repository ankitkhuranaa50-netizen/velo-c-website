import re, pathlib
A = pathlib.Path("src/App.tsx"); src = A.read_text(); log = []

def rx(pat, rep, label, count=0):
    global src
    new, n = re.subn(pat, rep, src, count=count)
    if n: src = new; log.append(("OK", label, n))
    else: log.append(("FAIL", label, 0))

rx(r'(import [^\n]*premium\.css[^\n]*)', r'\1\nimport "./fix.css";', "fix.css import", 1)
rx(r'>\s*(?:🎮|🛠️|🎬|💎|⚡)\s*</div>', '></div>', "emoji tiles")
rx(r'(type="submit"[\s\S]{0,300}?Send Message\s*</button>\s*)</div>', r'\1</form>', "form close", 1)
rx(r'<button\s+(?=onClick=)', '<button type="button" ', "button types")

def nav(slug, label):
    rx(r'<button\s+onClick=\{\(\)\s*=>\s*scrollToSection\("' + slug + r'"\)\}\s+className="([^"]*)"\s*>\s*' + label + r'\s*</button>',
       r'<a href="#' + slug + r'" className="\1">' + label + '</a>', "nav " + label.lower())
nav("about-section", "About")
nav("contact-section", "Contact")

for lab, href in [("Terms of Service","/terms"),("Privacy Policy","/privacy"),
                  ("Contact","#contact-section"),("About","#about-section")]:
    rx(r'(\{ label: "' + lab + r'",\s*href: )"#"\s*\}', r'\1"' + href + r'" }', "footer " + lab)

A.write_text(src)
for s, l, n in log: print(f"{s:5} {l:22} {n}")
print(f"\nFAIL: {sum(1 for s,_,_ in log if s=='FAIL')}")
