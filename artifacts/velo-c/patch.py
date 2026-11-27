import re, subprocess, pathlib

repo = subprocess.run(["git","-C","/data/data/com.termux/files/home/velo-c","remote","get-url","origin"],
                      capture_output=True, text=True).stdout.strip().replace(".git","")
repo = repo.replace("git@github.com:","https://github.com/")

A = pathlib.Path("src/App.tsx"); H = pathlib.Path("index.html")
src = A.read_text(); html = H.read_text()
log = []

def sub(old, new, label, target="app", count=1):
    global src, html
    buf = src if target == "app" else html
    n = buf.count(old)
    if n == 0:
        log.append(("FAIL", label)); return
    buf = buf.replace(old, new, count)
    if target == "app": src = buf
    else: html = buf
    log.append(("OK", label))

sub('content="width=device-width, initial-scale=1.0, maximum-scale=1"',
    'content="width=device-width, initial-scale=1.0"', "viewport zoom", "html")
sub('</head>', '''    <link rel="canonical" href="https://velo-c-website-velo-c.vercel.app/" />
    <meta property="og:url" content="https://velo-c-website-velo-c.vercel.app/" />
    <meta property="og:image" content="https://velo-c-website-velo-c.vercel.app/og-image.jpg" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta name="twitter:image" content="https://velo-c-website-velo-c.vercel.app/og-image.jpg" />
    <meta name="theme-color" content="#ffffff" />
  </head>''', "meta tags", "html")

sub('import "./premium.css";', 'import "./premium.css";\nimport "./fix.css";', "fix.css import")
sub('gap-2 opacity-70"', 'gap-2"', "CTA opacity")
sub('background: "linear-gradient(135deg, #4b5563, #374151)"', 'background: "#0f172a"', "CTA color")
sub('🏆 Trusted by Global Companies', 'Trusted by Global Companies', "marquee emoji")
sub('{ label: "About", href: "#" }', '{ label: "About", href: "#about-section" }', "footer about")
sub('{ label: "Contact", href: "#" }', '{ label: "Contact", href: "#contact-section" }', "footer contact")
sub('{ label: "Terms of Service", href: "#" }', '{ label: "Terms of Service", href: "/terms" }', "footer terms")
sub('{ label: "Privacy Policy", href: "#" }', '{ label: "Privacy Policy", href: "/privacy" }', "footer privacy")
sub('<button className="text-sm font-semibold text-gray-300 hover:text-blue-400 transition-colors">About</button>',
    '<a href="#about-section" className="text-sm font-semibold text-gray-300 hover:text-blue-400 transition-colors">About</a>', "nav about")
sub('<button className="text-sm font-semibold text-gray-300 hover:text-blue-400 transition-colors">Contact</button>',
    '<a href="#contact-section" className="text-sm font-semibold text-gray-300 hover:text-blue-400 transition-colors">Contact</a>', "nav contact")
sub('<button className="text-sm font-semibold text-gray-300 hover:text-blue-400 transition-colors">Dashboard</button>',
    '<button type="button" className="text-sm font-semibold text-gray-300 hover:text-blue-400 transition-colors">Dashboard</button>', "nav dashboard")
sub('<div className="vc-fields flex flex-col gap-4">',
    '<form className="vc-fields flex flex-col gap-4" onSubmit={handleContactSubmit} noValidate>', "form open")
sub('onClick={handleContactSubmit}', 'type="submit"', "submit button")
sub('placeholder="Your name (optional)"', 'aria-label="Your name" id="vc-name" name="name" autoComplete="name" placeholder="Your name (optional)"', "name input")
sub('placeholder="Your email (so we can reply)"', 'aria-label="Your email" id="vc-email" name="email" type="email" required autoComplete="email" placeholder="Your email (so we can reply)"', "email input")
sub('placeholder="Describe your problem or feedback..."', 'aria-label="Your message" id="vc-msg" name="message" required placeholder="Describe your problem or feedback..."', "textarea")
sub('>🎮</div>', '></div>', "emoji game"); sub('>🛠️</div>', '></div>', "emoji ai")
sub('>🎬</div>', '></div>', "emoji video"); sub('>💎</div>', '></div>', "emoji premium")
sub('>⚡</div>', '></div>', "emoji about")
sub('href="https://github.com/"', f'href="{repo}"', "github link")
sub('>120+</div>', '>150+</div>', "stats align")

src2 = re.sub(r'(Send Message\s*</button>\s*)</div>', r'\1</form>', src, count=1)
if src2 != src:
    src = src2; log.append(("OK", "form close"))
else:
    log.append(("FAIL", "form close"))

A.write_text(src); H.write_text(html)
for s, l in log: print(f"{s:5} {l}")
print(f"\nFAIL: {sum(1 for s,_ in log if s=='FAIL')}")
