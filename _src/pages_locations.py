"""Location pages and the locations hub (criteria Part 5 blueprint). Data in locations_data.py."""
from common import *  # noqa: F401,F403

LOC = {s: (n, z) for s, n, z in LOCATIONS}


def render(p):
    url = f"/locations/{p['slug']}/"
    name, _ = LOC[p["slug"]]
    p = {**p, "desc": f"{p['desc']} Call {PHONE_DISPLAY}."}
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)  # noqa: E731
    th = "".join(f'<th scope="col">{h}</th>' for h in ("Problem", "Where it shows up", "What helps"))
    tr = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in p["problems"])
    why = "".join(f"<h3>{esc(h)}</h3><p>{b}</p>" for h, b in p["why"])
    svc = "".join(f'<li><a href="/services/{s}/">{esc(n)}</a></li>' for s, n, _ in SERVICES)
    near = "".join(f'<li><a href="/locations/{s}/">AC repair in {esc(LOC[s][0])}</a></li>' for s in p["nearby"])
    h = f"""
<section class="hero svc"><div class="wrap">
<h1>{esc(p['h1'])}</h1>
<p class="lead">{p['lead']}</p>
<p>{tel_link()} <a class="btn alt" href="/contact/">Send a request</a></p>
<ul class="chips">{li(esc(c) for c in p['chips'])}</ul>
</div></section>
<div class="wrap content">
<p class="answer"><strong>Quick answer:</strong> {p['quick']}</p>
<h2>{esc(p['why_h'])}</h2>
{p['why_intro']}
{why}
<h2>Common AC problems in {esc(p['short'])}</h2>
<div class="tablewrap"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>
<h2>{esc(p['tips_h'])}</h2>
<ul class="checks">{li(p['tips'])}</ul>
<h2>{esc(p['topic_h'])}</h2>
{p['topic']}
{cta_box(*p['cta'])}
{faq_html(p['faqs'], 'AC questions in ' + p['short'])}
<h2>AC repair services in {esc(p['short'])}</h2>
<ul class="pills"><li><a href="/">AC repair in Wesley Chapel</a></li>{svc}</ul>
<h2>Nearby areas covered</h2>
<ul class="pills">{near}<li><a href="/locations/">All areas served</a></li></ul>
<section class="sources"><h2>Sources</h2><ul>{li(f'<a href="{u}" rel="noopener">{esc(t)}</a>' for t, u in p['sources'])}</ul>
<p class="reviewed">Last reviewed {LAST_REVIEWED}. Check local rules. See the <a href="/editorial-policy/">editorial policy</a>.</p></section>
</div>"""
    node = {"@type": "Service", "@id": DOMAIN + url + "#service", "name": p["h1"],
            "serviceType": "Air conditioning repair", "description": strip_tags(p["quick"]), "url": DOMAIN + url,
            "provider": {"@id": BIZ_ID}, "areaServed": p["place"],
            "availableChannel": {"@type": "ServiceChannel", "servicePhone": {
                "@type": "ContactPoint", "telephone": PHONE_TEL, "contactType": "customer service"},
                "serviceUrl": DOMAIN + "/contact/"}}
    about = [{"@id": BIZ_ID}, thing("Air conditioning", "https://en.wikipedia.org/wiki/Air_conditioning")]
    nodes = [org_node(), website_node(), business_node(),
             webpage_node(url, p["title"], p["desc"], about=about, mentions=[thing(*m) for m in p["mentions"]],
                          citation=[u for _, u in p["sources"]]), node, faq_node(url, p["faqs"])]
    return dict(url=url, title=p["title"], description=p["desc"], h_body=h, schema_nodes=nodes,
                trail=[("Locations", "/locations/"), (name, url)])


def hub(pages):
    url = "/locations/"
    title = "AC Repair Areas Near Wesley Chapel, FL | Cooling Pros"
    desc = ("AC repair areas near Wesley Chapel, FL: neighborhoods in 33543, 33544 and 33545, plus Zephyrhills, Lutz, "
            f"Land O' Lakes and Dade City. Call {PHONE_DISPLAY}.")
    cardtext = {p["slug"]: p["card"] for p in pages}
    cards = "".join(
        f'<a class="card" href="/locations/{s}/"><h3>{esc(n)}</h3><p>{esc(cardtext[s])}</p><span class="more">ZIP {esc(z)}</span></a>'
        for s, n, z in LOCATIONS)
    rows = [
        ("Wesley Chapel (33543, 33544, 33545)", "Pasco County", "Homes from the 1970s to brand new, most since 2000"),
        ('<a href="/locations/zephyrhills/">Zephyrhills</a>', "City inside the limits, Pasco County outside", "Manufactured homes and seasonal residents"),
        ('<a href="/locations/lutz/">Lutz</a>', "Hillsborough or Pasco County, by address", "Lake lots, additions and golf communities"),
        ('<a href="/locations/land-o-lakes/">Land O\' Lakes</a>', "Pasco County", "Older estates, 2000s subdivisions and new builds"),
        ('<a href="/locations/dade-city/">Dade City</a>, San Antonio and St. Leo', "Dade City Building Department", "Historic houses, mini-splits and rural homes")]
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    inner = f"""<p class="lead">Calls and requests are connected with independent local AC providers across Wesley Chapel, east Pasco County and Lutz. Pick your area to see what goes wrong most often there.</p>
<h2>AC repair near Wesley Chapel: areas served</h2>
<div class="cards">{cards}</div>
<h2>How the areas differ</h2>
<p>Housing age and permit rules change within a few miles. A repair to equipment you already own is simple in each place, but new equipment needs a permit from the right office.</p>
<div class="tablewrap"><table><thead><tr><th scope="col">Area</th><th scope="col">Who issues AC permits</th><th scope="col">What stands out</th></tr></thead><tbody>{tr}</tbody></table></div>
<p>For symptoms and common faults, start with <a href="/">AC repair in Wesley Chapel</a> or see <a href="/services/">all AC services</a>.</p>
{cta_box("Not sure if your street is covered?", "Call with your ZIP code. Your call is connected with a local provider where one is available.")}"""
    items = [{"@type": "ListItem", "position": i + 1, "url": f"{DOMAIN}/locations/{s}/", "name": n}
             for i, (s, n, _) in enumerate(LOCATIONS)]
    nodes = [org_node(), website_node(), webpage_node(url, title, desc, page_type="CollectionPage"),
             {"@type": "ItemList", "@id": DOMAIN + url + "#list", "itemListElement": items}]
    return dict(url=url, title=title, description=desc, trail=[("Locations", url)], schema_nodes=nodes,
                h_body=f'<div class="wrap content"><h1>AC Repair Areas Near Wesley Chapel, FL</h1>{inner}</div>')
