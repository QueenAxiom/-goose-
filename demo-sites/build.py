"""Builds the 5 Axiom portfolio demo sites from one template.

Run: python demo-sites/build.py  ->  writes demo-sites/<slug>/index.html
Each page is self-contained (inline CSS/JS, Google Fonts, hosted background video).
"""
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parent

ICONS = {
    "drop": '<path d="M12 3s6 6.4 6 11a6 6 0 0 1-12 0c0-4.6 6-11 6-11z"/>',
    "wrench": '<path d="M14.7 6.3a4 4 0 0 0 5 5L21 13l-8 8-3-3 1.3-1.3-6-6L4 12l-1-1 4-4 1 1-1.3 1.3 6 6"/>',
    "flame": '<path d="M12 3c1 3 4 5 4 9a4 4 0 0 1-8 0c0-2 1-3 2-4 0 2 1 3 2 3 0-3-1-5 0-8z"/>',
    "tooth": '<path d="M7 3c-2 0-3 2-3 4 0 3 1 5 2 8s1 6 3 6 1-5 3-5 1 5 3 5 2-3 3-6 2-5 2-8c0-2-1-4-3-4s-3 1-5 1-3-1-5-1z"/>',
    "sparkle": '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 16l.7 2 2 .7-2 .7-.7 2-.7-2-2-.7 2-.7z"/>',
    "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "scale": '<path d="M12 3v18M5 21h14M6 7h12"/><path d="M6 7l-3 7a3 3 0 0 0 6 0zM18 7l-3 7a3 3 0 0 0 6 0z"/>',
    "doc": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
    "home": '<path d="M3 11l9-7 9 7v10H3z"/><path d="M9 21v-6h6v6"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "calc": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h2M14 12h2M8 16h2M14 16h2"/>',
    "coin": '<circle cx="12" cy="12" r="9"/><path d="M15 9.5c-.5-1-1.6-1.5-3-1.5-1.7 0-3 .8-3 2s1.3 1.7 3 2 3 .8 3 2-1.3 2-3 2c-1.4 0-2.5-.5-3-1.5M12 6v2M12 16v2"/>',
    "hammer": '<path d="M14 6l4 4-9 9-4-4z"/><path d="M13 3l8 8-2 2-8-8z"/>',
    "ruler": '<path d="M3 17L17 3l4 4L7 21z"/><path d="M7 13l2 2M10 10l2 2M13 7l2 2"/>',
    "kitchen": '<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M4 10h16M8 6.5h2M8 14v3"/>',
}

SITES = [
    dict(
        slug="plumber", name="Bowfront Plumbing", short="Bowfront", font="Archivo:wght@500;700;800",
        display="'Archivo'", bg="#06141c", ink="#eaf6fb", accent="#3fc1ff", accent2="#0a2a3a",
        video="https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261029_082855_33e4e0ed-977a-4046-8463-3e4e2a1d12ce.mp4",
        eyebrow="24/7 Emergency Plumbing · Calgary", title=["Burst pipe", "at 2 a.m.?", "We're there by 3."],
        sub="Licensed Calgary plumbers on call every hour of every day. Flat-rate quotes before we touch a wrench.",
        stats=[("45", "min avg. arrival"), ("4,800", "jobs done"), ("4.9", "star rating")],
        statement="A leak doesn't wait for business hours, so neither do we. One call gets a licensed plumber, a flat price before any work, and a clean floor when we leave.",
        services=[("drop", "Emergency repairs", "Burst pipes, floods and no-water calls, answered by a real person and dispatched in minutes."),
                  ("flame", "Water heaters", "Same-day tank and tankless installs, with the old unit hauled away at no charge."),
                  ("wrench", "Drains & sewer", "Camera inspection, hydro-jetting and clean-outs that fix the cause, not just the clog.")],
        reviews=[("Jenna", "Bridgeland", "Pipe burst on a Sunday night. They were at my door in 40 minutes and had it fixed before midnight."),
                 ("Marcus", "Tuscany", "Quoted a flat price, stuck to it, and left the basement cleaner than they found it."),
                 ("Priya", "Mahogany", "New water heater installed the same day I called. Friendly, fast and fair.")],
        about="Family-run since 2009, Bowfront is a crew of 14 licensed journeymen who live in the city they serve. Every truck is stocked to finish most jobs on the first visit.",
        cta="Book a plumber", phone="(403) 555-0142", hours="Open 24 hours, 7 days a week",
    ),
    dict(
        slug="dental", name="Ridgeline Dental", short="Ridgeline", font="Fraunces:opsz,wght@9..144,400;9..144,600",
        display="'Fraunces'", bg="#f3f5fb", ink="#14203a", accent="#4a6cf7", accent2="#dfe5fb", light=True,
        video="https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20260815_034306_165449ef-7d2e-4e81-850f-1939c5cb442d.mp4",
        eyebrow="Family & Cosmetic Dentistry · Calgary", title=["Dentistry that", "feels like", "a day off."],
        sub="Heated chairs, noise-cancelling headphones and dentists who explain everything first. New patients welcome this week.",
        stats=[("12", "years in Calgary"), ("9,000+", "happy patients"), ("0", "pressure, ever")],
        statement="Most people put off the dentist because of how it feels. We built a clinic around fixing that: calm rooms, clear prices, and no surprises on the bill.",
        services=[("tooth", "Checkups & cleaning", "Gentle exams, digital X-rays with 80% less radiation, and a clear plan in plain words."),
                  ("sparkle", "Cosmetic & whitening", "Whitening, veneers and clear aligners, designed with a preview of your new smile."),
                  ("shield", "Emergency care", "Same-day appointments for pain, chips and broken teeth. We direct-bill most insurers.")],
        reviews=[("Alicia", "Kensington", "I've been nervous about dentists my whole life. This was the first visit I didn't dread."),
                 ("Tom", "Signal Hill", "They direct-billed my insurance and I paid nothing out of pocket. Easiest checkup ever."),
                 ("Nadia", "Altadore", "Chipped a tooth on a Friday and was seen within two hours. Looks perfect.")],
        about="Ridgeline is a team of four dentists and eight hygienists in a bright, modern clinic with free parking and evening hours for working families.",
        cta="Book a visit", phone="(403) 555-0177", hours="Mon–Thu 7am–8pm · Fri–Sat 8am–4pm",
    ),
    dict(
        slug="law", name="Harlow & Pike", short="Harlow & Pike", font="Cormorant+Garamond:wght@500;600;700",
        display="'Cormorant Garamond'", bg="#0d0b08", ink="#f3ead8", accent="#c9a25b", accent2="#2a2116",
        video="https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261022_042705_33276241-8c58-4a03-b4e8-765d6c616afd.mp4",
        eyebrow="Barristers & Solicitors · Calgary", title=["Serious counsel.", "Straight answers.", "Fixed fees."],
        sub="Business, real estate and estate law for Albertans who want a lawyer who returns calls the same day.",
        stats=[("28", "years of practice"), ("1,200+", "matters closed"), ("24h", "reply guarantee")],
        statement="Legal problems feel bigger when nobody explains them. We tell you where you stand, what it will cost, and what happens next, before you sign anything.",
        services=[("scale", "Business law", "Incorporations, shareholder agreements and contracts that hold up when it matters."),
                  ("home", "Real estate", "Purchases, sales and refinancing closed on time, with every document checked twice."),
                  ("doc", "Wills & estates", "Wills, powers of attorney and probate handled with care for the family left behind.")],
        reviews=[("David", "Mount Royal", "Clear fixed fee, no surprises, and the deal closed two days early."),
                 ("Sarah", "Aspen Woods", "They walked my mother through her will patiently. Professional and kind."),
                 ("Kevin", "Beltline", "Returned my call within the hour and solved a contract mess I'd stressed over for weeks.")],
        about="Founded in 1998, Harlow & Pike is a six-lawyer downtown firm known for plain language, fixed-fee pricing and partners who handle your file personally.",
        cta="Book a consultation", phone="(403) 555-0119", hours="Mon–Fri 8am–6pm · Evenings by appointment",
    ),
    dict(
        slug="accounting", name="Ledgerline Accounting", short="Ledgerline", font="Space+Grotesk:wght@500;600;700",
        display="'Space Grotesk'", bg="#05110d", ink="#e8f5ef", accent="#3ddc97", accent2="#0d2a20",
        video="https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261029_081741_7bb1aae0-3619-4e82-9e97-ff05925508fe.mp4",
        eyebrow="CPA Firm for Small Business · Calgary", title=["Keep more", "of what", "you earn."],
        sub="Bookkeeping, tax and payroll for Alberta business owners, with one monthly price and a CPA you can actually text.",
        stats=[("$18K", "avg. tax saved"), ("350+", "businesses served"), ("100%", "CRA deadlines met")],
        statement="You started a business to do the work you love, not to fight with spreadsheets. We handle the numbers every month so tax season is just another week.",
        services=[("calc", "Bookkeeping", "Monthly books closed by the 10th, with a one-page report that shows exactly where your money went."),
                  ("coin", "Corporate & personal tax", "T2 and T1 returns planned all year to legally lower what you owe."),
                  ("chart", "Payroll & advisory", "Payroll, GST filings and a quarterly call to plan growth, hiring and cash flow.")],
        reviews=[("Ryan", "Evanston", "They found deductions my last accountant missed for three years. Paid for itself many times over."),
                 ("Mei", "Inglewood", "One flat monthly price and I can text my CPA. I'll never go back to shoeboxes."),
                 ("Chris", "Cranston", "Payroll, GST and year-end all handled. I finally sleep in April.")],
        about="Ledgerline is a team of seven CPAs and bookkeepers who work only with small and growing Alberta businesses: trades, clinics, agencies and retailers.",
        cta="Book a free review", phone="(403) 555-0163", hours="Mon–Fri 8:30am–5:30pm",
    ),
    dict(
        slug="renovation", name="Foothill Build Co.", short="Foothill", font="Syne:wght@600;700;800",
        display="'Syne'", bg="#0b0b0a", ink="#f4f1ea", accent="#ff7a2f", accent2="#2a170b",
        video="https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20260503_144509_89e2d612-8af2-45c3-90f4-4831bc60715d.mp4",
        eyebrow="Design-Build Renovations · Calgary", title=["Build the home", "you keep", "scrolling for."],
        sub="Kitchens, basements and full-home renovations designed, permitted and built by one crew, on one fixed schedule.",
        stats=[("320+", "homes renovated"), ("94%", "finished on schedule"), ("5yr", "workmanship warranty")],
        statement="Renovations go wrong when five companies point fingers. With us, one team designs it, permits it and builds it, and you get a fixed date on day one.",
        services=[("kitchen", "Kitchens & baths", "Custom cabinetry, stone and tile, designed in 3D so you see it before we build it."),
                  ("hammer", "Basement development", "Legal suites, home theatres and gyms, fully permitted and inspected."),
                  ("ruler", "Full-home renovations", "Open up floor plans, add light and bring tired homes up to modern code.")],
        reviews=[("Laura", "Marda Loop", "Our kitchen was done a week early and looks like a magazine spread."),
                 ("Jason", "Auburn Bay", "Legal basement suite, permits and all, with zero headaches. The rent covers half our mortgage."),
                 ("Emma", "Bowness", "One project manager, one schedule, and they actually stuck to it.")],
        about="Foothill is a design-build firm of 22 designers and trades, building across Calgary since 2011. Every project gets one project manager from first sketch to final walk-through.",
        cta="Book a design call", phone="(403) 555-0188", hours="Mon–Sat 8am–6pm",
    ),
]

TEMPLATE = Template(r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>$name | Calgary</title>
<meta name="description" content="$sub">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='8' fill='$accent_enc'/></svg>">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=$font&family=Inter+Tight:wght@400;500;600&display=swap" rel="stylesheet">
<style>
html,body{background:$bg;color:$ink;margin:0}
:root{--bg:$bg;--ink:$ink;--accent:$accent;--deep:$accent2;--muted:color-mix(in srgb,var(--ink) 62%,transparent);--line:color-mix(in srgb,var(--ink) 14%,transparent);--card:color-mix(in srgb,var(--ink) 5%,transparent);--display:$display,serif;--r:18px}
*{box-sizing:border-box}
body{font:400 17px/1.6 'Inter Tight',system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:hidden}
a{color:inherit;text-decoration:none}
:focus-visible{outline:2px solid var(--accent);outline-offset:3px;border-radius:6px}
.wrap{width:min(1200px,100% - 40px);margin-inline:auto}
/* nav */
nav{position:fixed;inset:16px 0 auto;z-index:20;display:flex;justify-content:center;pointer-events:none}
.bar{pointer-events:auto;display:flex;align-items:center;gap:28px;padding:10px 10px 10px 22px;border-radius:999px;background:color-mix(in srgb,var(--bg) 55%,transparent);backdrop-filter:blur(18px) saturate(1.4);-webkit-backdrop-filter:blur(18px) saturate(1.4);border:1px solid var(--line);transition:transform .5s cubic-bezier(.2,.8,.2,1)}
.logo{font:700 19px/1 var(--display);letter-spacing:-.02em;display:flex;align-items:center;gap:10px;white-space:nowrap}
.logo i{width:12px;height:12px;border-radius:50%;background:var(--accent);box-shadow:0 0 18px var(--accent)}
.links{display:flex;gap:22px;font-size:14px;color:var(--muted)}
.links a:hover{color:var(--ink)}
.btn{display:inline-flex;align-items:center;gap:10px;min-height:46px;padding:0 22px;border-radius:999px;background:var(--accent);color:$on_accent;font:600 15px/1 'Inter Tight',sans-serif;border:0;cursor:pointer;transition:transform .25s,box-shadow .25s;white-space:nowrap}
.btn:hover{transform:translateY(-2px);box-shadow:0 12px 30px -8px var(--accent)}
.btn svg{width:16px;height:16px;transition:transform .25s}.btn:hover svg{transform:translate(2px,-2px)}
.btn.ghost{background:transparent;color:var(--ink);border:1px solid var(--line)}
.btn.ghost:hover{box-shadow:none;border-color:var(--ink)}
/* hero */
.hero{position:relative;min-height:100svh;display:flex;align-items:flex-end;overflow:hidden;isolation:isolate}
.hero video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2;transform:scale(1.08);transition:transform 2.4s cubic-bezier(.2,.8,.2,1)}
.loaded .hero video{transform:scale(1)}
.hero::after{content:"";position:absolute;inset:0;z-index:-1;background:$scrim}
.hero .wrap{padding:140px 0 56px}
.eyebrow{display:inline-flex;align-items:center;gap:10px;font:600 12px/1 'Inter Tight';letter-spacing:.18em;text-transform:uppercase;color:var(--ink);padding:9px 14px;border-radius:999px;background:color-mix(in srgb,var(--bg) 40%,transparent);border:1px solid var(--line);backdrop-filter:blur(10px)}
.eyebrow b{width:7px;height:7px;border-radius:50%;background:var(--accent);animation:pulse 2s infinite}
@keyframes pulse{50%{box-shadow:0 0 0 6px color-mix(in srgb,var(--accent) 0%,transparent)}0%{box-shadow:0 0 0 0 var(--accent)}}
h1{font:$h1_weight clamp(46px,8.4vw,128px)/.92 var(--display);letter-spacing:-.045em;margin:26px 0 0;text-shadow:0 10px 40px rgba(0,0,0,$shadow)}
h1 .ln{display:block;overflow:hidden;padding-bottom:.06em}
h1 .ln span{display:block;transform:translateY(110%);transition:transform 1.1s cubic-bezier(.2,.8,.2,1)}
h1 .ln:last-child span{color:var(--accent)}
.loaded h1 .ln span{transform:none}
.hero-row{display:flex;justify-content:space-between;align-items:flex-end;gap:40px;margin-top:34px;flex-wrap:wrap}
.hero p.sub{max-width:520px;font-size:19px;color:var(--ink);opacity:.9;margin:0}
.ctas{display:flex;gap:12px;margin-top:24px;flex-wrap:wrap}
.stats{display:flex;gap:10px}
.stat{padding:18px 20px;min-width:136px;border-radius:var(--r);background:color-mix(in srgb,var(--bg) 45%,transparent);border:1px solid var(--line);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px)}
.stat strong{display:block;font:700 34px/1 var(--display);letter-spacing:-.03em}
.stat span{font-size:13px;color:var(--muted)}
.rise{opacity:0;transform:translateY(18px);transition:opacity .9s ease,transform .9s cubic-bezier(.2,.8,.2,1)}
.loaded .rise,.in .rise,.rise.in{opacity:1;transform:none}
/* statement */
.statement{padding:clamp(100px,16vw,200px) 0}
.statement p{font:500 clamp(28px,4.2vw,58px)/1.18 var(--display);letter-spacing:-.03em;margin:0;max-width:1060px}
.statement .w{color:color-mix(in srgb,var(--ink) 18%,transparent);transition:color .25s}
.statement .w.on{color:var(--ink)}
.kicker{font:600 12px/1 'Inter Tight';letter-spacing:.2em;text-transform:uppercase;color:var(--accent);margin-bottom:28px;display:block}
/* services */
section h2{font:600 clamp(34px,5vw,64px)/1 var(--display);letter-spacing:-.04em;margin:0 0 48px;max-width:720px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.card{position:relative;padding:34px 30px 36px;border-radius:var(--r);background:var(--card);border:1px solid var(--line);overflow:hidden;transition:transform .45s cubic-bezier(.2,.8,.2,1),border-color .3s}
.card::before{content:"";position:absolute;inset:0;background:radial-gradient(420px circle at var(--mx,50%) var(--my,0%),color-mix(in srgb,var(--accent) 22%,transparent),transparent 60%);opacity:0;transition:opacity .4s}
.card:hover{transform:translateY(-6px);border-color:color-mix(in srgb,var(--accent) 50%,transparent)}
.card:hover::before{opacity:1}
.card>*{position:relative}
.ico{width:54px;height:54px;border-radius:14px;display:grid;place-items:center;background:var(--deep);color:var(--accent);margin-bottom:56px}
.ico svg{width:26px;height:26px;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
.num{position:absolute;top:30px;right:30px;font:500 13px/1 'Inter Tight';color:var(--muted)}
.card h3{font:600 26px/1.1 var(--display);letter-spacing:-.02em;margin:0 0 12px}
.card p{margin:0;color:var(--muted);font-size:16px}
/* reviews */
.reviews{padding:clamp(100px,14vw,170px) 0}
.quote{display:flex;flex-direction:column;justify-content:space-between;min-height:280px}
.stars{display:flex;gap:4px;color:var(--accent);margin-bottom:22px}
.stars svg{width:18px;height:18px;fill:currentColor}
.quote blockquote{margin:0;font:500 21px/1.4 var(--display);letter-spacing:-.01em}
.who{display:flex;align-items:center;gap:12px;margin-top:28px;font-size:15px}
.who i{width:40px;height:40px;border-radius:50%;display:grid;place-items:center;background:var(--deep);color:var(--accent);font:700 15px/1 'Inter Tight';font-style:normal}
.who small{display:block;color:var(--muted);font-size:13px}
/* about */
.about{display:grid;grid-template-columns:1.2fr 1fr;gap:clamp(40px,6vw,100px);align-items:center}
.about p.lead{font:500 clamp(22px,2.4vw,30px)/1.35 var(--display);letter-spacing:-.015em;margin:0}
.tiles{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.tile{padding:26px;border-radius:var(--r);border:1px solid var(--line);background:var(--card)}
.tile strong{font:700 44px/1 var(--display);letter-spacing:-.04em;display:block;color:var(--accent)}
.tile span{color:var(--muted);font-size:14px}
/* contact */
.contact{margin:clamp(100px,14vw,170px) 0 0;padding:clamp(70px,10vw,130px) 0;position:relative;overflow:hidden;border-top:1px solid var(--line)}
.contact::before{content:"";position:absolute;width:900px;height:900px;left:50%;top:-30%;translate:-50% 0;background:radial-gradient(circle,color-mix(in srgb,var(--accent) 26%,transparent),transparent 62%);filter:blur(20px);animation:drift 14s ease-in-out infinite alternate}
@keyframes drift{to{translate:-40% 8%}}
.contact .wrap{position:relative;text-align:center}
.contact h2{margin:0 auto 22px;max-width:900px;font-size:clamp(44px,7vw,104px);line-height:.95}
.contact p{color:var(--muted);margin:0 0 34px;font-size:18px}
.contact .ctas{justify-content:center}
.meta{display:flex;justify-content:center;gap:28px;margin-top:38px;color:var(--muted);font-size:15px;flex-wrap:wrap}
.meta span{display:inline-flex;gap:8px;align-items:center}
.meta svg{width:16px;height:16px;fill:none;stroke:var(--accent);stroke-width:1.8}
footer{padding:34px 0 40px;border-top:1px solid var(--line);font-size:14px;color:var(--muted)}
footer .wrap{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap}
footer .demo{width:100%;font-size:11px;color:color-mix(in srgb,var(--ink) 34%,transparent);margin-top:14px}
@media (max-width:860px){
 .links{display:none}.bar{gap:14px}.bar .btn{min-height:42px;padding:0 16px;font-size:14px}
 .grid3,.about{grid-template-columns:1fr}
 .stats{width:100%}.stat{flex:1;min-width:0;padding:14px}.stat strong{font-size:26px}
 .hero video{object-position:$mobile_pos}
 .ico{margin-bottom:34px}.quote{min-height:0}
}
@media (max-width:420px){.logo{font-size:16px}.stat span{font-size:12px}}
@media (prefers-reduced-motion:reduce){*,*::before{animation:none!important;transition:none!important}h1 .ln span,.rise{transform:none!important;opacity:1!important}}
</style>
</head>
<body>
<nav><div class="bar">
 <a class="logo" href="#top"><i></i>$short</a>
 <div class="links"><a href="#services">Services</a><a href="#reviews">Reviews</a><a href="#about">About</a><a href="#contact">Contact</a></div>
 <a class="btn" href="#contact">$cta</a>
</div></nav>

<header class="hero" id="top">
 <video autoplay muted loop playsinline preload="auto" aria-hidden="true" src="$video"></video>
 <div class="wrap">
  <span class="eyebrow rise" style="transition-delay:.15s"><b></b>$eyebrow</span>
  <h1>$title_html</h1>
  <div class="hero-row">
   <div class="rise" style="transition-delay:.75s">
    <p class="sub">$sub</p>
    <div class="ctas"><a class="btn" href="#contact">$cta $arrow</a><a class="btn ghost" href="tel:$tel">Call $phone</a></div>
   </div>
   <div class="stats rise" style="transition-delay:.95s">$stats_html</div>
  </div>
 </div>
</header>

<main>
<section class="statement wrap"><span class="kicker">Why $short</span><p data-fill>$statement</p></section>

<section class="wrap" id="services">
 <span class="kicker">What we do</span>
 <h2 class="rise">Three things, done properly.</h2>
 <div class="grid3">$services_html</div>
</section>

<section class="reviews wrap" id="reviews">
 <span class="kicker">What our customers say</span>
 <h2 class="rise">Calgary keeps calling us back.</h2>
 <div class="grid3">$reviews_html</div>
</section>

<section class="wrap about" id="about">
 <div><span class="kicker">About us</span><p class="lead rise">$about</p></div>
 <div class="tiles rise">$tiles_html</div>
</section>

<section class="contact" id="contact"><div class="wrap">
 <span class="kicker">Get started</span>
 <h2 class="rise">Ready when you are.</h2>
 <p class="rise">Pick a time that suits you. We'll confirm within the hour.</p>
 <div class="ctas rise"><a class="btn" href="tel:$tel">$cta $arrow</a><a class="btn ghost" href="tel:$tel">$phone</a></div>
 <div class="meta rise">
  <span><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>$hours</span>
  <span><svg viewBox="0 0 24 24"><path d="M12 21s-7-6-7-11a7 7 0 0 1 14 0c0 5-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>Serving Calgary &amp; area</span>
 </div>
</div></section>
</main>

<footer><div class="wrap">
 <span>&copy; 2026 $name</span><span>$phone</span>
 <span class="demo">Demo site by Axiom Enterprises — sample content for portfolio.</span>
</div></footer>

<script>
(()=>{
 const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
 requestAnimationFrame(()=>setTimeout(()=>document.body.classList.add('loaded'),60));
 // count-up stats
 const count=el=>{const t=el.dataset.n,m=t.match(/[\d,.]+/);if(!m||reduce)return;const end=parseFloat(m[0].replace(/,/g,'')),dec=(m[0].split('.')[1]||'').length,comma=m[0].includes(',');const t0=performance.now();const f=n=>{const p=Math.min(1,(n-t0)/1600),v=end*(1-Math.pow(1-p,3));let s=v.toFixed(dec);if(comma)s=Number(s).toLocaleString('en-US');el.textContent=t.replace(m[0],s);if(p<1)requestAnimationFrame(f)};requestAnimationFrame(f)};
 setTimeout(()=>document.querySelectorAll('[data-n]').forEach(count),900);
 // reveal on scroll
 const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.15});
 document.querySelectorAll('main .rise').forEach((el,i)=>{el.style.transitionDelay=(i%3)*90+'ms';io.observe(el)});
 // word fill
 const p=document.querySelector('[data-fill]');p.innerHTML=p.textContent.trim().split(/\s+/).map(w=>'<span class="w">'+w+'</span>').join(' ');
 const ws=[...p.querySelectorAll('.w')];
 const fill=()=>{const r=p.getBoundingClientRect(),vh=innerHeight;const prog=Math.min(1,Math.max(0,(vh*.85-r.top)/(r.height+vh*.35)));const n=reduce?ws.length:Math.round(prog*ws.length);ws.forEach((w,i)=>w.classList.toggle('on',i<n))};
 addEventListener('scroll',fill,{passive:true});fill();
 // cursor glow on cards
 document.querySelectorAll('.card').forEach(c=>c.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect();c.style.setProperty('--mx',e.clientX-r.left+'px');c.style.setProperty('--my',e.clientY-r.top+'px')}));
 // hide nav on scroll down
 let ly=0;const bar=document.querySelector('.bar');addEventListener('scroll',()=>{const y=scrollY;bar.style.transform=y>ly&&y>300?'translateY(-120px)':'none';ly=y},{passive:true});
})();
</script>
</body>
</html>
""")

ARROW = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M4 12L12 4M5 4h7v7"/></svg>'
STAR = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1.5l2.6 5.5 6 .7-4.4 4.1 1.2 5.9L10 14.8l-5.4 2.9 1.2-5.9L1.4 7.7l6-.7z"/></svg>'


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")


def build(s):
    light = s.get("light", False)
    title_html = "".join(
        f'<span class="ln"><span style="transition-delay:{0.25 + i * 0.12:.2f}s">{esc(t)}</span></span>'
        for i, t in enumerate(s["title"]))
    stats_html = "".join(f'<div class="stat"><strong data-n="{v}">{v}</strong><span>{esc(l)}</span></div>' for v, l in s["stats"])
    services_html = "".join(
        f'<article class="card rise"><span class="num">0{i + 1}</span><div class="ico"><svg viewBox="0 0 24 24">{ICONS[ic]}</svg></div>'
        f'<h3>{esc(t)}</h3><p>{esc(d)}</p></article>' for i, (ic, t, d) in enumerate(s["services"]))
    reviews_html = "".join(
        f'<figure class="card quote rise" style="margin:0"><div><div class="stars" aria-label="5 out of 5 stars">{STAR * 5}</div>'
        f'<blockquote>&ldquo;{esc(q)}&rdquo;</blockquote></div><figcaption class="who"><i>{n[0]}</i><span>{esc(n)}<small>{esc(h)}, Calgary</small></span></figcaption></figure>'
        for n, h, q in s["reviews"])
    tiles_html = "".join(f'<div class="tile"><strong>{v}</strong><span>{esc(l)}</span></div>' for v, l in s["stats"]) + \
        '<div class="tile"><strong>YYC</strong><span>Local, licensed &amp; insured</span></div>'
    html = TEMPLATE.substitute(
        name=esc(s["name"]), short=esc(s["short"]), font=s["font"], display=s["display"],
        bg=s["bg"], ink=s["ink"], accent=s["accent"], accent2=s["accent2"],
        accent_enc=s["accent"].replace("#", "%23"),
        on_accent="#ffffff" if light else "#0a0a0a",
        h1_weight="600" if light or "Cormorant" in s["display"] else "700",
        shadow="0" if light else ".35",
        scrim=("linear-gradient(180deg,rgba(243,245,251,.15) 0%,rgba(243,245,251,.35) 45%,rgba(243,245,251,.96) 100%)" if light
               else "linear-gradient(180deg,rgba(0,0,0,.45) 0%,rgba(0,0,0,.15) 35%,rgba(0,0,0,.55) 70%," + s["bg"] + " 100%)"),
        mobile_pos="50% 40%", video=s["video"], eyebrow=esc(s["eyebrow"]), title_html=title_html,
        sub=esc(s["sub"]), cta=esc(s["cta"]), arrow=ARROW, phone=s["phone"],
        tel="+1" + "".join(c for c in s["phone"] if c.isdigit()), stats_html=stats_html,
        statement=esc(s["statement"]), services_html=services_html, reviews_html=reviews_html,
        about=esc(s["about"]), tiles_html=tiles_html, hours=esc(s["hours"]))
    out = ROOT / s["slug"] / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    return out


if __name__ == "__main__":
    for site in SITES:
        print(build(site))
