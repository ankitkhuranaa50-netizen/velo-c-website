import re, pathlib
p = pathlib.Path("src/App.tsx"); s = p.read_text()
for slug, lab in [("about-section","About"), ("contact-section","Contact")]:
    pat = (r'<button([^<]*?)onClick=\{\(\) => scrollTo\("' + slug +
           r'"\)\}([^<]*?)>\s*' + lab + r'\s*</button>')
    s, n = re.subn(pat, lambda m: ('<a href="#' + slug + '"' + m.group(1) +
                   'onClick={() => scrollTo("' + slug + '")}' + m.group(2) +
                   '>' + lab + '</a>'), s)
    print(("OK  " if n else "FAIL"), "nav", lab, n)
p.write_text(s)
