"""Generate theme-aware SVG assets for the GitHub profile README."""
import os, sys
from html import escape

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

THEMES = {
    "dark": dict(bg="#0d1117", card="#161b22", card2="#1c2129", border="#30363d", text="#e6edf3",
                 muted="#8b949e", faint="#6e7681", grid="#21262d", green="#3fb950", amber="#d29922",
                 red="#f85149", blue="#58a6ff", purple="#bc8cff", orange="#f0883e", chipbg="#21262d"),
    "light": dict(bg="#ffffff", card="#ffffff", card2="#f6f8fa", border="#d0d7de", text="#1f2328",
                  muted="#59636e", faint="#818b98", grid="#eaeef2", green="#1a7f37", amber="#9a6700",
                  red="#cf222e", blue="#0969da", purple="#8250df", orange="#bc4c00", chipbg="#eff2f5"),
}
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"


def style(t):
    return f"""<style>
.s{{font-family:{SANS}}} .m{{font-family:{MONO}}}
.t{{fill:{t['text']}}} .mu{{fill:{t['muted']}}} .fa{{fill:{t['faint']}}}
.b{{font-weight:700}} .sb{{font-weight:600}}
@keyframes fade{{from{{opacity:0;transform:translateY(4px)}}to{{opacity:1;transform:none}}}}
@keyframes blink{{0%,49%{{opacity:1}}50%,100%{{opacity:0}}}}
@keyframes pulse{{0%{{r:9;opacity:.7}}100%{{r:22;opacity:0}}}}
.cur{{animation:blink 1.1s step-end infinite}}
.pulse{{animation:pulse 1.8s ease-out infinite}}
</style>"""


def svg(w, h, t, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(title)}"><title>{escape(title)}</title>{style(t)}'
            f'<defs><pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">'
            f'<circle cx="1.5" cy="1.5" r="1.2" fill="{t["grid"]}"/></pattern>'
            f'<clipPath id="card"><rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="14"/></clipPath></defs>{body}</svg>')


def frame(w, h, t, dots=True):
    s = f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="14" fill="{t["card"]}" stroke="{t["border"]}"/>'
    if dots:
        s += f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="url(#dots)"/>'
    return s


def chip(x, y, label, t, color=None, size=13, mono=True, pad=10, h=26):
    color = color or t["muted"]
    w = int(len(label) * size * (0.61 if mono else 0.56)) + pad * 2
    cls = "m" if mono else "s"
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h//2}" fill="{t["chipbg"]}" stroke="{t["border"]}"/>'
            f'<text x="{x + w/2}" y="{y + h/2 + size*0.36}" text-anchor="middle" class="{cls}" font-size="{size}" '
            f'fill="{color}">{escape(label)}</text>'), w


# ---------------------------------------------------------------- header
def header(t):
    W, H = 1200, 320
    b = frame(W, H, t)
    b += f'<rect x="0" y="0" width="{W}" height="4" fill="{t["green"]}" clip-path="url(#card)"/>'
    b += (f'<text x="56" y="74" class="m mu" font-size="15">~/anishkun <tspan fill="{t["green"]}">$</tspan> whoami'
          f'</text><rect class="cur" x="222" y="61" width="9" height="17" fill="{t["green"]}"/>')
    b += '<text x="54" y="138" class="s t b" font-size="58" letter-spacing="-1">Anish Kunda</text>'
    b += (f'<text x="56" y="180" class="s sb" font-size="22" fill="{t["blue"]}">Backend Engineer'
          f'<tspan fill="{t["faint"]}"> · </tspan>AI Agents<tspan fill="{t["faint"]}"> · </tspan>Distributed Systems</text>')
    b += ('<text x="56" y="214" class="s mu" font-size="17">Correctness-first backends, and AI agents that '
          'stay inside their guardrails.</text>')
    # status pill
    label = "Open to full-time roles  ·  U.S. Citizen  ·  Frisco, TX  ·  Open to relocation"
    pw = int(len(label) * 13 * 0.585) + 48
    b += (f'<rect x="56" y="240" width="{pw}" height="32" rx="16" fill="{t["chipbg"]}" stroke="{t["border"]}"/>'
          f'<circle cx="76" cy="256" r="5" fill="{t["green"]}"/>'
          f'<circle class="pulse" cx="76" cy="256" r="9" fill="none" stroke="{t["green"]}" stroke-width="1.5"/>'
          f'<text x="95" y="260.5" class="m t" font-size="13">{escape(label)}</text>')
    # invariants panel
    px, py, pw2, ph = 760, 44, 384, 232
    b += (f'<rect x="{px}" y="{py}" width="{pw2}" height="{ph}" rx="10" fill="{t["card2"]}" stroke="{t["border"]}"/>'
          f'<path d="M{px} {py+34}h{pw2}" stroke="{t["border"]}"/>')
    for i, c in enumerate(("#ff5f57", "#febc2e", "#28c840")):
        b += f'<circle cx="{px+20+i*16}" cy="{py+17}" r="5" fill="{c}"/>'
    b += f'<text x="{px+pw2-16}" y="{py+22}" text-anchor="end" class="m fa" font-size="12">invariants.test</text>'
    rows = ["24 concurrent retries → 1 debit", "LLM never computes a price", "tenant rows isolated by RLS",
            "580+ tests, 0 live model calls", "12 PRs merged upstream"]
    for i, r in enumerate(rows):
        y = py + 66 + i * 27
        b += (f'<g class="f" style="animation-delay:{.25 + i*.22:.2f}s">'
              f'<text x="{px+20}" y="{y}" class="m" font-size="13.5" fill="{t["green"]}">✓</text>'
              f'<text x="{px+42}" y="{y}" class="m t" font-size="13.5">{escape(r)}</text></g>')
    b += (f'<g class="f" style="animation-delay:1.5s"><text x="{px+20}" y="{py+ph-16}" class="m" font-size="12.5">'
          f'<tspan fill="{t["green"]}">5 passed</tspan><tspan fill="{t["faint"]}">  ·  0 failed  ·  correctness-first</tspan>'
          f'</text></g>')
    return svg(W, H, t, b, "Anish Kunda: Backend Engineer, AI Agents, Distributed Systems")


# ---------------------------------------------------------------- TrialGuard hero
def trialguard(t):
    W, H = 1200, 440
    b = frame(W, H, t)
    b += f'<rect x="0" y="0" width="{W}" height="4" fill="{t["amber"]}" clip-path="url(#card)"/>'
    b += f'<text x="56" y="54" class="m b" font-size="13" fill="{t["amber"]}" letter-spacing="1.5">★ FEATURED PROJECT</text>'
    b += '<text x="54" y="100" class="s t b" font-size="40" letter-spacing="-.5">TrialGuard</text>'
    b += ('<text x="56" y="132" class="s mu" font-size="18">Multi-tenant fraud-detection API that catches repeat '
          'free-trial abuse in SaaS, and explains every score.</text>')
    c, _ = chip(1144 - 150, 70, "View repo  ↗", t, t["blue"], size=13)
    b += c.replace(f'x="{1144-150}"', 'x="994"')

    top, bh = 166, 128
    def box(x, w, title, color=None):
        return (f'<rect x="{x}" y="{top}" width="{w}" height="{bh}" rx="10" fill="{t["card2"]}" '
                f'stroke="{color or t["border"]}"/>'
                f'<text x="{x+16}" y="{top+28}" class="m b" font-size="12" fill="{t["faint"]}" letter-spacing="1">'
                f'{escape(title)}</text>')
    def arrow(x1, x2):
        y = top + bh/2
        return (f'<path d="M{x1+4} {y}H{x2-6}" stroke="{t["faint"]}" stroke-width="1.6" stroke-dasharray="3 4"/>'
                f'<path d="M{x2-10} {y-5}l6 5-6 5" fill="none" stroke="{t["faint"]}" stroke-width="1.6"/>')

    # 1 signup
    b += box(56, 168, "01 · SIGNUP")
    b += '<text x="72" y="228" class="s t sb" font-size="19">New trial user</text>'
    b += f'<text x="72" y="256" class="m" font-size="12.5" fill="{t["blue"]}">POST /v1/assess</text>'
    b += '<text x="72" y="276" class="m fa" font-size="12">JS · Node · Python</text>'
    b += arrow(224, 260)
    # 2 signals
    b += box(260, 252, "02 · SIGNALS")
    for i, s in enumerate(("email", "network", "device", "velocity")):
        cx, cy = 276 + (i % 2) * 112, 210 + (i // 2) * 40
        cc, _ = chip(cx, cy, s, t, t["text"], size=13)
        b += cc
    b += arrow(512, 548)
    # 3 engine
    b += box(548, 196, "03 · RISK ENGINE")
    b += '<text x="564" y="228" class="s t sb" font-size="19">Weighted rules</text>'
    b += '<text x="564" y="252" class="s mu" font-size="13.5">category caps · linkage gate</text>'
    b += f'<text x="564" y="276" class="m" font-size="12" fill="{t["amber"]}">reason: DEVICE_REUSED</text>'
    b += arrow(744, 780)
    # 4 score gauge
    b += box(780, 150, "04 · SCORE")
    gx, gy, r = 855, 262, 46
    b += (f'<path d="M{gx-r} {gy} A{r} {r} 0 0 1 {gx+r} {gy}" fill="none" stroke="{t["grid"]}" stroke-width="9" stroke-linecap="round"/>'
          f'<path d="M{gx-r} {gy} A{r} {r} 0 0 1 {gx+r*0.913:.1f} {gy-r*0.407:.1f}" fill="none" stroke="{t["red"]}" '
          f'stroke-width="9" stroke-linecap="round"/>'
          f'<text x="{gx}" y="{gy-4}" text-anchor="middle" class="s t b" font-size="30">87</text>'
          f'<text x="{gx}" y="{gy+18}" text-anchor="middle" class="m fa" font-size="11">/ 100 risk</text>')
    b += arrow(930, 966)
    # 5 decision
    b += box(966, 178, "05 · DECISION")
    for i, (lab, col, on) in enumerate((("Allow", t["green"], False), ("Verify", t["amber"], False),
                                         ("Restrict", t["red"], True))):
        y = top + 42 + i * 28
        fill = col if on else t["chipbg"]
        tc = "#ffffff" if on else col
        b += (f'<rect x="982" y="{y}" width="146" height="23" rx="11.5" fill="{fill}" stroke="{col}" '
              f'stroke-opacity="{1 if on else .55}"/>'
              f'<text x="1055" y="{y+16}" text-anchor="middle" class="s sb" font-size="13" fill="{tc}">{lab}</text>')

    # stats
    stats = [("290", "tests"), ("10 ms", "p95 latency (local)"), ("3 SDKs", "browser SDK: 21 KB gzipped"),
             ("RLS + KMS", "tenant isolation · PII encryption")]
    sw = (1088 - 3 * 16) / 4
    for i, (big, small) in enumerate(stats):
        x = 56 + i * (sw + 16)
        b += (f'<rect x="{x}" y="318" width="{sw:.0f}" height="66" rx="10" fill="{t["card2"]}" stroke="{t["border"]}"/>'
              f'<text x="{x+18}" y="347" class="s t b" font-size="22">{escape(big)}</text>'
              f'<text x="{x+18}" y="370" class="s mu" font-size="13">{escape(small)}</text>')
    b += ('<text x="56" y="414" class="m fa" font-size="13">TypeScript · Fastify · PostgreSQL · Valkey · BullMQ · '
          'Next.js · Stripe · OpenAPI 3.1 · AWS · Terraform</text>')
    return svg(W, H, t, b, "TrialGuard: multi-tenant fraud-detection API. Signup to signals to risk engine to score to decision.")


# ---------------------------------------------------------------- project cards
ICONS = {
    "brain": lambda c: (f'<circle cx="20" cy="20" r="11" fill="none" stroke="{c}" stroke-width="2"/>'
                        f'<circle cx="20" cy="20" r="4" fill="{c}"/><circle cx="20" cy="20" r="17" fill="none" '
                        f'stroke="{c}" stroke-width="1.5" stroke-dasharray="3 4"/>'),
    "ledger": lambda c: ''.join(f'<rect x="7" y="{8+i*9}" width="{26 - (i%2)*8}" height="5" rx="2" fill="{c}" '
                                f'opacity="{1-i*.18}"/>' for i in range(4)),
    "wave": lambda c: ''.join(f'<rect x="{6+i*6}" y="{20-h/2}" width="3.5" height="{h}" rx="1.75" fill="{c}"/>'
                              for i, h in enumerate((8, 18, 28, 14, 22, 10))),
    "log": lambda c: ''.join(f'<rect x="{5+i*10}" y="12" width="8" height="16" rx="2" fill="{c}" '
                             f'opacity="{.35+i*.2}"/>' for i in range(4)) +
                     f'<path d="M5 33h32" stroke="{c}" stroke-width="2"/>',
}


def card(t, name, sub, lines, chips, tech, accent, icon):
    W, H = 580, 236
    a = t[accent]
    b = frame(W, H, t, dots=False)
    b += f'<rect x="1" y="16" width="4" height="{H-32}" rx="2" fill="{a}"/>'
    b += (f'<g transform="translate(30 28)"><rect width="40" height="40" rx="10" fill="{t["chipbg"]}" '
          f'stroke="{t["border"]}"/>{ICONS[icon](a)}</g>')
    b += f'<text x="86" y="49" class="s t b" font-size="22">{escape(name)}</text>'
    b += f'<text x="86" y="70" class="s mu" font-size="14.5">{escape(sub)}</text>'
    b += f'<text x="{W-28}" y="48" text-anchor="end" class="s" font-size="20" fill="{t["faint"]}">↗</text>'
    for i, ln in enumerate(lines):
        y = 108 + i * 24
        b += (f'<circle cx="35" cy="{y-5}" r="2.5" fill="{a}"/>'
              f'<text x="46" y="{y}" class="s t" font-size="14.5">{escape(ln)}</text>')
    x = 30
    for c in chips:
        cc, w = chip(x, 156, c, t, a, size=12.5)
        b += cc
        x += w + 8
    b += f'<text x="30" y="212" class="m fa" font-size="12.5">{escape(tech)}</text>'
    return svg(W, H, t, b, f"{name}: {sub}")


CARDS = {
    "relife": ("ReLife", "Self-improving personal agent",
               ["Acts through MCP servers behind a fail-closed permission layer",
                "ACT-R-style memory: strengthens with use, decays over time"],
               ["580+ tests", "0 live model calls", "human-approved actions"],
               "Python · Claude Agent SDK · MCP · FastAPI · SQLite FTS5", "purple", "brain"),
    "apexpay": ("ApexPay", "Event-driven financial ledger",
                ["Ordered pessimistic locks: no double-spends, no deadlocks",
                 "Transactional Outbox → RabbitMQ with confirms and 2 DLQs"],
                ["24 retries → 1 debit", "59 tests", "Testcontainers"],
                "Java 21 · Spring Boot 3 · PostgreSQL · RabbitMQ · OpenTelemetry", "green", "ledger"),
    "voice": ("AI Phone Ordering", "Real-time voice agent for restaurants",
              ["Twilio → Deepgram → LangGraph → ElevenLabs, live on the call",
               "LLM never touches prices; hands off to staff when needed"],
              ["< 500 ms round trip", "exact POS payloads"],
              "Python · FastAPI · WebSockets · LangGraph · Gemini", "blue", "wave"),
    "broker": ("Message Broker", "Durable disk-backed FIFO queue from scratch",
               ["Append-only, length-prefixed log with zero-copy NIO I/O",
                "Crash-safe partial records, logical offsets, thread-safe"],
               ["0 dependencies", "throughput benchmark"],
               "Java · NIO · FileChannel · ByteBuffer", "orange", "log"),
}


# ---------------------------------------------------------------- open source
OSS = [("Weblate", "Python · Django", "6.2K", 4, "Glossary flags · icon colours · editor state · exact-match TM scoring"),
       ("Chroma", "Go", "5.1K", 3, "AWK lexer: regexes, conditionals, continuations · Terraform string escapes"),
       ("OpenAlgo", "Python", "3.1K", 2, "Upstox tick sizes paise → rupees · no Close on squared-off positions"),
       ("i18next", "JavaScript", "8.7K", 1, "Language-code formatting when taking the language part"),
       ("Bigcapital", "TypeScript", "4.3K", 1, "Estimate PDF prints the discounted total, discount and adjustment"),
       ("SchemaStore", "JSON Schema", "3.9K", 1, "FUNDING.yml schema accepts GitHub's own template")]


def oss(t):
    W = 1200
    rh, top = 58, 172
    H = top + rh * len(OSS) + 34
    b = frame(W, H, t)
    b += f'<rect x="0" y="0" width="{W}" height="4" fill="{t["green"]}" clip-path="url(#card)"/>'
    stats = [("12", "PRs merged upstream", t["green"]), ("6", "projects", t["text"]),
             ("31K+", "combined GitHub stars", t["amber"]), ("+5", "in review at PennyLane", t["purple"])]
    sw = (1088 - 3 * 16) / 4
    for i, (big, small, col) in enumerate(stats):
        x = 56 + i * (sw + 16)
        b += (f'<rect x="{x:.0f}" y="36" width="{sw:.0f}" height="96" rx="10" fill="{t["card2"]}" stroke="{t["border"]}"/>'
              f'<text x="{x+20:.0f}" y="84" class="s b" font-size="38" fill="{col}">{big}</text>'
              f'<text x="{x+20:.0f}" y="112" class="s mu" font-size="14">{small}</text>')
    # column heads
    for x, lab in ((56, "PROJECT"), (262, "STARS"), (362, "MERGED"), (480, "WHAT I FIXED")):
        b += f'<text x="{x}" y="{top-10}" class="m fa b" font-size="11.5" letter-spacing="1">{lab}</text>'
    for i, (name, lang, stars, n, what) in enumerate(OSS):
        y = top + i * rh
        b += f'<path d="M56 {y}H1144" stroke="{t["border"]}"/>'
        b += (f'<g class="f" style="animation-delay:{.15+i*.12:.2f}s">'
              f'<text x="56" y="{y+26}" class="s t b" font-size="17">{name}</text>'
              f'<text x="56" y="{y+45}" class="m fa" font-size="12">{lang}</text>'
              f'<text x="262" y="{y+34}" class="s sb" font-size="15" fill="{t["amber"]}">★ '
              f'<tspan class="t">{stars}</tspan></text>')
        for k in range(4):
            on = k < n
            b += (f'<rect x="{362 + k*22}" y="{y+21}" width="16" height="16" rx="4" '
                  f'fill="{t["green"] if on else t["chipbg"]}" stroke="{t["green"] if on else t["border"]}"/>')
        b += f'<text x="480" y="{y+34}" class="s mu" font-size="14.5">{escape(what)}</text></g>'
    b += f'<path d="M56 {top + rh*len(OSS)}H1144" stroke="{t["border"]}"/>'
    return svg(W, H, t, b, "Open source: 12 merged PRs across Weblate, Chroma, OpenAlgo, i18next, Bigcapital and SchemaStore")


# ---------------------------------------------------------------- timeline
TL = [("FEB 2025", "Hackathon winner", "1st of 100+ teams", "amber"),
      ("NOV 2025", "SWE Intern", "Nishi Tech Solutions", "blue"),
      ("APR 2026", "ApexPay", "financial ledger", "green"),
      ("JUN 2026", "ReLife", "self-improving agent", "purple"),
      ("AUG 2026", "B.Tech CSE (AI & ML)", "CGPA 8.59 / 10", "blue"),
      ("SEP 2026 → NOW", "TrialGuard + OSS", "12 PRs merged upstream", "green")]


def timeline(t):
    W, H = 1200, 210
    b = frame(W, H, t)
    ly = 92
    step = 1088 / len(TL)
    b += f'<path d="M56 {ly}H1144" stroke="{t["border"]}" stroke-width="2"/>'
    for i, (d, title, sub, col) in enumerate(TL):
        cx = 56 + step * i + step / 2
        c = t[col]
        last = i == len(TL) - 1
        b += f'<g class="f" style="animation-delay:{.1+i*.15:.2f}s">'
        b += f'<text x="{cx:.0f}" y="{ly-30}" text-anchor="middle" class="m b" font-size="12.5" fill="{c}" letter-spacing=".5">{d}</text>'
        if last:
            b += f'<circle class="pulse" cx="{cx:.0f}" cy="{ly}" r="9" fill="none" stroke="{c}" stroke-width="2"/>'
        b += (f'<circle cx="{cx:.0f}" cy="{ly}" r="9" fill="{t["card"]}" stroke="{c}" stroke-width="3"/>'
              f'<circle cx="{cx:.0f}" cy="{ly}" r="3.5" fill="{c}"/>')
        b += f'<text x="{cx:.0f}" y="{ly+42}" text-anchor="middle" class="s t b" font-size="16">{escape(title)}</text>'
        b += f'<text x="{cx:.0f}" y="{ly+64}" text-anchor="middle" class="s mu" font-size="13.5">{escape(sub)}</text></g>'
    return svg(W, H, t, b, "Timeline: hackathon win Feb 2025, internship Nov 2025, ApexPay, ReLife, B.Tech Aug 2026, TrialGuard and open source")


for theme, t in THEMES.items():
    files = {"header": header(t), "trialguard": trialguard(t), "oss": oss(t), "timeline": timeline(t)}
    for k, v in CARDS.items():
        files[f"card-{k}"] = card(t, *v[:4], v[4], v[5], v[6])
    for k, v in files.items():
        with open(os.path.join(OUT, f"{k}-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(v)
print("ok", sorted(os.listdir(OUT)))
