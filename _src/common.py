"""Shared site data, layout and helpers for Wesley Chapel Cooling Pros.

Run `python3 _src/build.py` from the repo root. Output goes to /public.
"""
import json
import html
import re

BRAND = "Wesley Chapel Cooling Pros"
DOMAIN = "https://acrepairwesleychapelfl.us"
PHONE_DISPLAY = "(800) 555-0199"      # swap for the real number before launch
PHONE_TEL = "+18005550199"
CITY = "Wesley Chapel"
STATE = "FL"
STATE_FULL = "Florida"
COUNTY = "Pasco County"
OWNER = "Anjam Javed"
LAST_REVIEWED = "December 24, 2026"
LAST_REVIEWED_ISO = "2026-12-24"

# Social profiles: platform home pages until the real profiles exist (owner decision 2026-12-24).
SOCIAL = [
    ("Facebook", "https://www.facebook.com/",
     '<path d="M14 8h3V4h-3c-2.8 0-4.5 1.8-4.5 4.6V11H7v4h2.5v9h4v-9h3l.5-4h-3.5V8.8c0-.5.3-.8.5-.8z"/>'),
    ("Instagram", "https://www.instagram.com/",
     '<path d="M12 7.3A4.7 4.7 0 1 0 12 16.7 4.7 4.7 0 0 0 12 7.3zm0 7.7a3 3 0 1 1 0-6 3 3 0 0 1 0 6zm4.9-7.9a1.1 1.1 0 1 1-2.2 0 1.1 1.1 0 0 1 2.2 0zM12 3.6c2.7 0 3 0 4.1.1 2.7.1 4 1.4 4.1 4.1.1 1.1.1 1.4.1 4.2s0 3.1-.1 4.2c-.1 2.7-1.4 4-4.1 4.1-1.1.1-1.4.1-4.1.1s-3.1 0-4.2-.1c-2.7-.1-4-1.4-4.1-4.1C3.6 15.1 3.6 14.8 3.6 12s0-3.1.1-4.2c.1-2.7 1.4-4 4.1-4.1 1.1-.1 1.4-.1 4.2-.1z"/>'),
    ("YouTube", "https://www.youtube.com/",
     '<path d="M21.6 7.2a2.5 2.5 0 0 0-1.8-1.8C18.3 5 12 5 12 5s-6.3 0-7.8.4A2.5 2.5 0 0 0 2.4 7.2 26 26 0 0 0 2 12a26 26 0 0 0 .4 4.8 2.5 2.5 0 0 0 1.8 1.8C5.7 19 12 19 12 19s6.3 0 7.8-.4a2.5 2.5 0 0 0 1.8-1.8A26 26 0 0 0 22 12a26 26 0 0 0-.4-4.8zM10 15V9l5.2 3L10 15z"/>'),
    ("X", "https://x.com/",
     '<path d="M17.8 3h3.1l-6.8 7.8L22 21h-6.2l-4.9-6.4L5.3 21H2.2l7.3-8.3L2 3h6.4l4.4 5.8L17.8 3zm-1.1 16.2h1.7L7.4 4.7H5.6l11.1 14.5z"/>'),
]

# slug, name, card line
SERVICES = [
    ("emergency-ac-repair", "Emergency AC Repair",
     "What to do when cooling stops in hot weather, and what counts as urgent."),
    ("ac-replacement", "AC Replacement",
     "Repair or replace, matched systems, SEER2, refrigerant changes and permits."),
    ("ac-installation", "AC Installation",
     "New systems, additions and garages: sizing, ducts, mini-splits and code."),
    ("ac-not-cooling", "AC Not Cooling Repair",
     "The system runs, but the house stays warm. Find out why."),
    ("ac-leaking-water", "AC Water Leak Repair",
     "Clogged drains, rusted pans, float switches and ceiling stains."),
    ("frozen-ac-coil", "Frozen AC Coil Repair",
     "Ice on the coil or copper line: how to thaw it and fix the cause."),
    ("ac-refrigerant-leak", "AC Refrigerant Leak Repair",
     "Finding the leak, repair choices and why a top-off isn't enough."),
    ("ac-capacitor-replacement", "AC Capacitor Replacement",
     "Humming units, slow starts and the small part behind them."),
    ("ac-maintenance", "AC Maintenance & Tune-Up",
     "What a real tune-up covers, when to book and what to do yourself."),
    ("heat-pump-repair", "Heat Pump Repair",
     "No heat, no cooling, ice on the coil and stuck reversing valves."),
]

# slug, name, ZIP codes
LOCATIONS = [
    ("meadow-pointe-wiregrass-ranch-saddlebrook", "Meadow Pointe, Wiregrass Ranch & Saddlebrook", "33543"),
    ("seven-oaks-lexington-oaks-quail-hollow", "Seven Oaks, Lexington Oaks & Quail Hollow", "33544"),
    ("epperson-watergrass-chapel-pines", "Epperson, Watergrass & Chapel Pines", "33545"),
    ("zephyrhills", "Zephyrhills", "33540, 33541, 33542"),
    ("lutz", "Lutz", "33548, 33549, 33558, 33559"),
    ("land-o-lakes", "Land O' Lakes", "34637, 34638, 34639"),
    ("dade-city", "Dade City", "33523, 33525, 33574, 33576"),
]

# Place names in "Local note" text that link to their area page (first mention per page).
PLACES = {
    "Meadow Pointe": 0, "Wiregrass Ranch": 0, "Saddlebrook": 0, "Seven Oaks": 1, "Lexington Oaks": 1, "Quail Hollow": 1,
    "Epperson": 2, "Watergrass": 2, "Chapel Pines": 2, "Union Park": 2, "Zephyrhills": 3, "Lutz": 4,
    "Land O' Lakes": 5, "Dade City": 6,
}


def link_places(text):
    """Link the first place name for each area page, leaving existing links alone."""
    done = set()
    for name in sorted(PLACES, key=lambda n: text.find(n) if n in text else 10 ** 6):
        slug = LOCATIONS[PLACES[name]][0]
        if slug in done or name not in text:
            continue
        parts = re.split(r"(<a\b.*?</a>)", text, flags=re.S)
        for k, part in enumerate(parts):
            if not part.startswith("<a") and name in part:
                parts[k] = part.replace(name, f'<a href="/locations/{slug}/">{name}</a>', 1)
                done.add(slug)
                break
        text = "".join(parts)
    return text


DISCLOSURE = (
    f"Referral disclosure: {BRAND} is a referral service and does not perform air conditioning, heating "
    "or repair work. Calls and form requests may be connected to independent, participating local service "
    "providers, and calls may be recorded for quality and training. Providers are responsible for their own "
    f"licenses, insurance, pricing and work. {BRAND} may be compensated when calls or requests are connected."
)

ORG_ID = f"{DOMAIN}/#organization"
SITE_ID = f"{DOMAIN}/#website"
BIZ_ID = f"{DOMAIN}/#business"


def esc(s):
    return html.escape(s, quote=True)


ICON_PHONE = ('<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="currentColor">'
              '<path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20'
              'c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>')


def tel_link(label=None, cls="btn"):
    label = label or f"Call {PHONE_DISPLAY}"
    return f'<a class="{cls}" href="tel:{PHONE_TEL}">{ICON_PHONE}<span>{esc(label)}</span></a>'


# Logo: a condenser fan above two airflow lines on a deep teal tile.
LOGO_SVG = ('<svg aria-hidden="true" width="34" height="34" viewBox="0 0 64 64">'
            '<rect width="64" height="64" rx="14" fill="#0f5c63"/>'
            '<circle cx="32" cy="25" r="16" fill="none" stroke="#e8f6f6" stroke-width="4"/>'
            '<path d="M32 25c-2-6 1-10 5-11 1 5-1 9-5 11zM32 25c6-2 10 1 11 5-5 1-9-1-11-5zM32 25c2 6-1 10-5 11-1-5 1-9 5-11zM32 25c-6 2-10-1-11-5 5-1 9 1 11 5z" fill="#e8f6f6"/>'
            '<path d="M14 49c6-4 12 4 18 0s12 4 18 0" stroke="#f2a07f" stroke-width="4" fill="none" stroke-linecap="round"/></svg>')

CRITICAL_CSS = """
:root{--ink:#18212b;--muted:#4a5563;--navy:#0f5c63;--navy-d:#083a40;--orange:#b83a1b;--orange-d:#8f2a12;
--bg:#ffffff;--soft:#eef7f7;--warm:#fdf4ee;--line:#d3e2e3;--max:1120px}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font:17px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:var(--ink);background:var(--bg)}
a{color:var(--navy)}a:hover{color:var(--orange-d)}
.wrap{max-width:var(--max);margin:0 auto;padding:0 20px}
.skip{position:absolute;left:-999px}.skip:focus{left:12px;top:12px;z-index:99;background:#fff;padding:8px 12px}
header.site{border-bottom:1px solid var(--line);background:#fff;position:sticky;top:0;z-index:50}
.hbar{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:66px}
.logo{display:flex;align-items:center;gap:10px;font-weight:800;font-size:1.12rem;color:var(--ink);text-decoration:none}
nav.main ul{list-style:none;margin:0;padding:0;display:flex;gap:4px;align-items:center}
nav.main a{display:block;padding:10px 12px;text-decoration:none;color:var(--ink);font-weight:600;border-radius:8px}
nav.main a:hover,nav.main a:focus{background:var(--soft);color:var(--navy-d)}
.btn{display:inline-flex;align-items:center;gap:8px;background:var(--orange);color:#fff;text-decoration:none;font-weight:700;
padding:12px 20px;border-radius:10px;border:0;line-height:1.2;cursor:pointer;font-size:1rem}
.btn:hover,.btn:focus{background:var(--orange-d);color:#fff}
.btn.alt{background:#fff;color:var(--navy-d);border:2px solid var(--navy)}
.hero{background:linear-gradient(160deg,var(--warm),#fff 45%,var(--soft));padding:48px 0 40px}
.hero .grid{display:grid;grid-template-columns:1.25fr .75fr;gap:32px;align-items:center}
h1{font-size:clamp(1.9rem,4vw,2.7rem);line-height:1.15;margin:0 0 14px;color:var(--navy-d)}
h2{font-size:clamp(1.45rem,2.6vw,1.85rem);line-height:1.25;margin:44px 0 14px;color:var(--navy-d)}
h3{font-size:1.2rem;margin:26px 0 8px}
.lead{font-size:1.15rem;color:var(--muted);margin:0 0 20px}
.chips{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0;margin:20px 0 0}
.chips li{background:#fff;border:1px solid var(--line);border-radius:999px;padding:6px 12px;font-size:.92rem;font-weight:600;color:var(--navy-d)}
.hero .btn{margin:0 6px 8px 0}
.menu-toggle{display:none}
@media (max-width:960px){
 nav.main{display:none}nav.main.open{display:block;position:absolute;left:0;right:0;top:66px;background:#fff;border-bottom:1px solid var(--line);padding:8px 20px 16px}
 nav.main.open ul{flex-direction:column;align-items:stretch}
 .menu-toggle{display:inline-flex;background:#fff;border:2px solid var(--navy);color:var(--navy-d);border-radius:8px;padding:8px 12px;font-weight:700}
 .hcall{display:none}.hero .grid{grid-template-columns:1fr}.hero-art{display:none}
 body{padding-bottom:64px}
}
"""


def breadcrumb_html(trail):
    if not trail:
        return ""
    items = ['<a href="/">Home</a>']
    for name, url in trail[:-1]:
        items.append(f'<a href="{url}">{esc(name)}</a>')
    items.append(f'<span aria-current="page">{esc(trail[-1][0])}</span>')
    return '<nav class="crumbs wrap" aria-label="Breadcrumb">' + ' <span aria-hidden="true">/</span> '.join(items) + '</nav>'


def breadcrumb_schema(trail, url):
    if not trail:
        return None
    els = [{"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"}]
    for i, (name, u) in enumerate(trail, start=2):
        els.append({"@type": "ListItem", "position": i, "name": name, "item": DOMAIN + u})
    return {"@type": "BreadcrumbList", "@id": DOMAIN + url + "#breadcrumb", "itemListElement": els}


def header_html():
    svc = "".join(f'<li><a href="/services/{s}/">{esc(n)}</a></li>' for s, n, _ in SERVICES)
    loc = "".join(f'<li><a href="/locations/{s}/">{esc(n)}</a></li>' for s, n, _ in LOCATIONS)
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="wrap hbar">
<a class="logo" href="/" aria-label="{BRAND} home">{LOGO_SVG}<span>{BRAND}</span></a>
<button class="menu-toggle" aria-expanded="false" aria-controls="mainnav">Menu</button>
<nav class="main" id="mainnav" aria-label="Main"><ul>
<li><a href="/">AC Repair</a></li>
<li class="dd"><a href="/services/">Services</a><ul class="sub">{svc}</ul></li>
<li class="dd"><a href="/locations/">Locations</a><ul class="sub">{loc}</ul></li>
<li><a href="/about/">About</a></li>
<li><a href="/contact/">Contact</a></li>
</ul></nav>
<div class="hcall">{tel_link(PHONE_DISPLAY)}</div>
</div></header>"""


def social_html():
    return '<ul class="social">' + "".join(
        f'<li><a href="{u}" rel="noopener" aria-label="{BRAND} on {n}">'
        f'<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="currentColor">{p}</svg></a></li>'
        for n, u, p in SOCIAL) + "</ul>"


def footer_html():
    svc = "".join(f'<li><a href="/services/{s}/">{esc(n)}</a></li>' for s, n, _ in SERVICES)
    areas = "".join(f'<li><a href="/locations/{s}/">{esc(n)}</a></li>' for s, n, _ in LOCATIONS)
    return f"""<section class="callband"><div class="wrap">
<h2>AC trouble in Wesley Chapel?</h2>
<p>Call to be connected with an independent local air conditioning provider serving Wesley Chapel and east Pasco County.</p>
{tel_link()} <a class="btn alt" href="/contact/">Send a request</a>
</div></section>
<footer class="site"><div class="wrap fgrid">
<div><a class="logo light" href="/">{LOGO_SVG}<span>{BRAND}</span></a>
<p>A referral service connecting Wesley Chapel, FL homeowners with independent local air conditioning and heating providers.</p>
<p><a class="ftel" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></p>
{social_html()}</div>
<div><h3>Services</h3><ul><li><a href="/">AC repair</a></li>{svc}</ul></div>
<div><h3>Areas</h3><ul>{areas}</ul></div>
<div><h3>Company</h3><ul>
<li><a href="/about/">About</a></li><li><a href="/contact/">Contact</a></li>
<li><a href="/disclaimer/">Disclaimer</a></li>
<li><a href="/editorial-policy/">Editorial policy</a></li><li><a href="/privacy-policy/">Privacy policy</a></li>
<li><a href="/terms/">Terms</a></li><li><a href="/accessibility/">Accessibility</a></li></ul></div>
</div>
<div class="wrap disclosure"><p>{esc(DISCLOSURE)} <a href="/disclaimer/">Read the full disclaimer</a>.</p>
<p>&copy; 2026 {BRAND}. Serving Wesley Chapel, {COUNTY}, {STATE_FULL}.</p></div>
</footer>
<div class="mcall">{tel_link(f"Call {PHONE_DISPLAY}", "btn block")}</div>"""


def page(*, url, title, description, h_body, schema_nodes, trail=None, robots="index,follow",
         og_type="website", og_image=None, published=None, **_ignored):
    """Return a complete HTML document."""
    canonical = DOMAIN + url
    graph = [n for n in schema_nodes if n]
    bc = breadcrumb_schema(trail, url) if trail else None
    if bc:
        graph.append(bc)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    assert len(title) <= 60, (url, len(title), title)
    assert len(description) <= 155, (url, len(description), description)
    return f"""<!doctype html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{DOMAIN}{og_image or '/assets/og-image.png'}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">{f'<meta property="article:published_time" content="{published}">' if published else ''}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">
<meta name="twitter:image" content="{DOMAIN}{og_image or '/assets/og-image.png'}">
<meta name="theme-color" content="#0f5c63">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<style>{" ".join(CRITICAL_CSS.split())}</style>
<link rel="stylesheet" href="/assets/site.css" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="/assets/site.css"></noscript>
<script type="application/ld+json">{ld}</script>
</head>
<body>
{header_html()}
{breadcrumb_html(trail)}
<main id="main">
{h_body}
</main>
{footer_html()}
<script src="/assets/site.js" defer></script>
</body>
</html>
"""


# ---------- schema helpers ----------

def org_node():
    return {
        "@type": "Organization", "@id": ORG_ID, "name": BRAND, "url": DOMAIN + "/",
        "logo": {"@type": "ImageObject", "url": DOMAIN + "/icon-512.png", "width": 512, "height": 512},
        "telephone": PHONE_TEL,
        "founder": {"@type": "Person", "name": OWNER},
        "publishingPrinciples": DOMAIN + "/editorial-policy/",
        "description": f"{BRAND} is a referral service that connects homeowners in Wesley Chapel, FL with "
                       "independent local air conditioning and heating providers.",
    }


def website_node():
    return {"@type": "WebSite", "@id": SITE_ID, "url": DOMAIN + "/", "name": BRAND,
            "publisher": {"@id": ORG_ID}, "inLanguage": "en-US"}


PASCO = {"@type": "AdministrativeArea", "name": "Pasco County, Florida",
         "sameAs": "https://en.wikipedia.org/wiki/Pasco_County,_Florida"}


def area_nodes():
    main = [{"@type": "Place", "name": "Wesley Chapel, Florida",
             "sameAs": "https://en.wikipedia.org/wiki/Wesley_Chapel,_Florida", "containedInPlace": PASCO}]
    pasco = {"@type": "AdministrativeArea", "name": "Pasco County, Florida"}
    hills = {"@type": "AdministrativeArea", "name": "Hillsborough County, Florida"}
    return main + [
        {"@type": "City", "name": "Zephyrhills", "containedInPlace": pasco},
        {"@type": "City", "name": "Dade City", "containedInPlace": pasco},
        {"@type": "Place", "name": "Land O' Lakes", "containedInPlace": pasco},
        {"@type": "Place", "name": "Lutz", "containedInPlace": hills},
    ]


def business_node():
    return {
        "@type": "HVACBusiness", "@id": BIZ_ID, "name": BRAND, "url": DOMAIN + "/",
        "telephone": PHONE_TEL, "image": DOMAIN + "/assets/og-image.png",
        "parentOrganization": {"@id": ORG_ID},
        "description": f"{BRAND} is a referral service. Calls and requests are connected to independent local "
                       "air conditioning and heating providers serving Wesley Chapel and east Pasco County, FL.",
        "areaServed": area_nodes(),
        "hasOfferCatalog": {
            "@type": "OfferCatalog", "name": "Air conditioning services in Wesley Chapel, FL",
            "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n,
                                                   "url": f"{DOMAIN}/services/{s}/"}}
                for s, n, _ in SERVICES
            ],
        },
    }


def webpage_node(url, name, description, about=None, mentions=None, citation=None, page_type="WebPage"):
    node = {"@type": page_type, "@id": DOMAIN + url + "#webpage", "url": DOMAIN + url, "name": name,
            "description": description, "isPartOf": {"@id": SITE_ID}, "inLanguage": "en-US",
            "dateModified": LAST_REVIEWED_ISO}
    if about:
        node["about"] = about
    if mentions:
        node["mentions"] = mentions
    if citation:
        node["citation"] = citation
    return node


def thing(name, wiki):
    return {"@type": "Thing", "name": name, "sameAs": wiki}


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)


def faq_node(url, faqs):
    return {"@type": "FAQPage", "@id": DOMAIN + url + "#faq",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in faqs]}


def faq_html(faqs, heading):
    items = "".join(f"<details><summary>{esc(q)}</summary><div>{a}</div></details>" for q, a in faqs)
    return f'<section class="faq"><h2>{esc(heading)}</h2>{items}</section>'


def cta_box(text, sub=""):
    sub_html = f"<p>{sub}</p>" if sub else ""
    return f'<aside class="cta"><p class="cta-h">{text}</p>{sub_html}{tel_link()}</aside>'


def clean(node):
    """Drop keys whose value is None (keeps JSON-LD tidy)."""
    return {k: v for k, v in node.items() if v is not None}


def ext(url, text):
    """In-text link to an outside source."""
    return f'<a href="{url}" rel="noopener">{text}</a>'


# Sources used across pages (one place to update).
U = {
    "permits": "https://www.pascocountyfl.gov/services/building_construction/index.php",
    "forms": "https://www.pascocountyfl.gov/services/building_construction/permits_and_forms.php",
    "dbpr": "https://www.myfloridalicense.com/wl11.asp",
    "cilb": "https://www2.myfloridalicense.com/construction-industry/",
    "s553": "https://www.flsenate.gov/Laws/Statutes/2025/0553.912",
    "s489": "https://flsenate.gov/Laws/Statutes/2024/489.127",
    "doe101": "https://www.energy.gov/sites/prod/files/HomeCooling101-final.pdf",
    "doeguide": "https://www.energy.gov/sites/default/files/2022-08/energy-saver-guide-2022.pdf",
    "doediag": "https://www1.eere.energy.gov/buildings/publications/pdfs/building_america/measure_guide_air_cond_diagnostics.pdf",
    "estar": "https://www.energystar.gov/saveathome/heating-cooling/maintenance-checklist",
    "epa608": "https://www.epa.gov/section608",
    "epahome": "https://www.epa.gov/ods-phaseout/homeowners-and-consumers-frequently-asked-questions",
    "epamold": "https://www.epa.gov/mold/mold-course-chapter-2",
    "nahb": "https://nahb.org/blog/2024/05/new-refrigerants-hvac",
    "seer2": "https://coralsprings.gov/Government/Departments/Building/Alerts-Upcoming-Changes/New-Energy-Efficiency-Standards",
    "cdc65": "https://www.cdc.gov/heat-health/risk-factors/heat-and-older-adults-aged-65.html",
    "ready": "https://www.ready.gov/heat",
    "duke": "https://www.duke-energy.com/rebates",
    "teco": "https://www.tampaelectric.com/492d34/siteassets/files/content/energyefficiencyprogramoverview.pdf",
    "wrec": "https://wrec.net/",
    "carriercap": "https://www.carrier.com/us/en/residential/hvac-resources/air-conditioners/ac-capacitor/",
    "nioshcap": "https://stacks.cdc.gov/view/cdc/170108/cdc_170108_DS1.pdf",
    "fbcdrain": "https://www.broward.org/CodeAppeals/AboutUs/Documents/FBC%206th%20Edition%20(2017)%20Amendments%20-%20Mechanical.pdf",
    "epaguide": "https://www.epa.gov/sites/default/files/2016-10/documents/moldguide12.pdf",
    "epar410": "https://www.epa.gov/ods-phaseout/technicians-and-contractors-frequent-questions",
    "census": "https://census.gov/quickfacts/fact/table/wesleychapelcdpflorida/PST045224",
}
