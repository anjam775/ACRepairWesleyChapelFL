from common import *  # noqa: F401,F403

URL = "/"
TITLE = "AC Repair Wesley Chapel, FL | Wesley Chapel Cooling Pros"
DESC = ("AC repair in Wesley Chapel, FL for warm air, water leaks, frozen coils and units that won't start. "
        f"Call {PHONE_DISPLAY} to reach a local provider.")

HERO_ART = """<svg class="hero-art" viewBox="0 0 420 330" width="420" height="330" role="img" aria-labelledby="ha-t">
<title id="ha-t">Split air conditioning system: an indoor air handler with its coil and drain line, joined by refrigerant lines to an outdoor condenser</title>
<rect x="0" y="292" width="420" height="38" fill="#dbe9e9"/>
<path d="M20 120 L125 46 L230 120" fill="none" stroke="#083a40" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M36 112 V292 H214 V112" fill="#ffffff" stroke="#083a40" stroke-width="5"/>
<rect x="76" y="134" width="84" height="138" rx="8" fill="#eef7f7" stroke="#0f5c63" stroke-width="4"/>
<path d="M88 206 l30 -44 l30 44" fill="none" stroke="#0f5c63" stroke-width="6" stroke-linejoin="round"/>
<path d="M94 190 h48 M104 176 h28" stroke="#0f5c63" stroke-width="3"/>
<rect x="86" y="212" width="64" height="8" rx="3" fill="#b83a1b"/>
<circle cx="118" cy="246" r="15" fill="none" stroke="#0f5c63" stroke-width="4"/>
<path d="M150 216 h34 v70" fill="none" stroke="#4a8fa0" stroke-width="5" stroke-dasharray="9 6"/>
<path d="M160 168 h130" stroke="#b8763e" stroke-width="7"/><path d="M160 182 h130" stroke="#b8763e" stroke-width="4"/>
<rect x="288" y="170" width="106" height="118" rx="8" fill="#ffffff" stroke="#083a40" stroke-width="5"/>
<path d="M300 212 h82 M300 226 h82 M300 240 h82 M300 254 h82 M300 268 h82" stroke="#9fc0c2" stroke-width="4"/>
<ellipse cx="341" cy="188" rx="38" ry="10" fill="#0f5c63"/>
<g font-size="13" font-family="system-ui,sans-serif" fill="#18212b">
<text x="84" y="128">Air handler</text><text x="306" y="160">Condenser</text><text x="218" y="158">Refrigerant</text>
<text x="222" y="236">Drain line</text></g><path d="M219 232 h-32" stroke="#4a5563" stroke-width="1.5"/>
</svg>"""

DRAIN_ART = """<figure><svg viewBox="0 0 720 230" width="720" height="230" role="img" aria-labelledby="dr-t">
<title id="dr-t">How a condensate drain works: water drips from the coil into a pan, runs through a trap and drain line to the outside, and a float switch shuts the system off if the line clogs</title>
<rect x="1" y="1" width="718" height="228" rx="14" fill="#f5fafa" stroke="#d3e2e3" stroke-width="2"/>
<path d="M60 110 l55 -76 l55 76" fill="none" stroke="#0f5c63" stroke-width="9" stroke-linejoin="round"/>
<path d="M76 88 h78 M92 66 h46" stroke="#0f5c63" stroke-width="4"/>
<path d="M44 120 v22 h142 v-22" fill="none" stroke="#083a40" stroke-width="6" stroke-linejoin="round"/>
<rect x="48" y="129" width="134" height="11" fill="#8cc3d1"/>
<path d="M186 136 h60 v38 h42 v-34 h250 v52" fill="none" stroke="#4a8fa0" stroke-width="10" stroke-linejoin="round"/>
<rect x="376" y="130" width="54" height="20" rx="8" fill="#6d8f4e"/>
<rect x="206" y="92" width="26" height="34" rx="5" fill="#fff" stroke="#b83a1b" stroke-width="4"/><path d="M219 126 v12" stroke="#b83a1b" stroke-width="4"/>
<path d="M600 40 V200" stroke="#083a40" stroke-width="5" stroke-dasharray="0"/>
<path d="M538 192 h100" stroke="#4a8fa0" stroke-width="10"/>
<g font-size="15" font-family="system-ui,sans-serif" fill="#18212b">
<text x="60" y="172">Coil and drain pan</text><text x="242" y="106">Float switch</text><text x="236" y="204">Trap</text>
<text x="354" y="118">Algae clog</text><text x="616" y="60">Outside</text><text x="616" y="80">wall</text></g></svg>
<figcaption>Water from the coil should drain outside. When algae blocks the line, a working float switch turns the system off before the pan overflows.</figcaption></figure>"""

FAQS = [
    ("Why is my AC running but not cooling the house?",
     "Start with the thermostat setting, the air filter and the outdoor unit. A clogged filter, a dirty coil, a failed "
     "capacitor, a refrigerant leak or a duct that has come apart can all leave the system running without cooling. If "
     "the filter is clean and both units run, the system needs testing with gauges and a meter."),
    ("Why is water dripping near my indoor unit?",
     "The condensate drain line is usually clogged with algae, or the coil froze and is now melting. Turn the system off, "
     "soak up the water and check whether the drain pan is full. Running it longer can damage the ceiling or floor."),
    ("Do I need a permit for AC repair in Wesley Chapel?",
     "Pasco County lists repair of existing air conditioning equipment as exempt from a permit. Mechanical work, such as "
     'installing or replacing equipment, does need one. See <a href="/services/ac-replacement/">AC replacement in Wesley Chapel</a>.'),
    ("Is it bad to keep running an AC with ice on it?",
     "Yes. Ice blocks airflow and can send liquid refrigerant back to the compressor, the most costly part. Switch cooling "
     "off, set the fan to On and let the ice melt. It can take several hours."),
    ("How do I check an AC contractor's license in Florida?",
     "Ask for the license number, then look it up on the Department of Business and Professional Regulation (DBPR) site. "
     "Air conditioning contractors hold a Class A or Class B license. The search is free."),
    ("Should I repair or replace an older AC?",
     "A single failed part on a sound system is usually worth repairing. A leaking coil or dead compressor on a system "
     "that is more than 10 years old is a good reason to compare quotes for both."),
    ("Which areas around Wesley Chapel are covered?",
     "Requests are connected with providers for ZIP codes 33543, 33544 and 33545, plus Zephyrhills, Lutz, Land O' Lakes "
     'and Dade City. See <a href="/locations/">all areas served</a>.'),
]

SOURCES = [
    ("Pasco County Building Construction Services: permits and violations", U["permits"]),
    ("Florida DBPR: license search", U["dbpr"]),
    ("Florida DBPR: construction industry license classes", U["cilb"]),
    ("U.S. Department of Energy: Energy Saver 101, home cooling (PDF)", U["doe101"]),
    ("ENERGY STAR: heating and cooling maintenance checklist", U["estar"]),
    ("U.S. EPA: Section 608 refrigerant rules", U["epa608"]),
    ("U.S. EPA: humidity and mold", U["epamold"]),
    ("U.S. Census Bureau: QuickFacts, Wesley Chapel CDP", U["census"]),
]


def body():
    svc_cards = "".join(
        f'<a class="card" href="/services/{s}/"><h3>{esc(n)}</h3><p>{esc(d)}</p><span class="more">{esc(n)} in Wesley Chapel</span></a>'
        for s, n, d in SERVICES)
    areas = "".join(f'<li><a href="/locations/{s}/">AC repair in {esc(n)}</a> <span class="zip">{esc(z)}</span></li>' for s, n, z in LOCATIONS)
    sources = "".join(f'<li><a href="{u}" rel="noopener">{esc(t)}</a></li>' for t, u in SOURCES)
    return f"""
<section class="hero"><div class="wrap grid">
<div>
<h1>AC Repair in Wesley Chapel, FL</h1>
<p class="lead">Warm air, water on the floor or a unit that won't start? One call connects you with an independent local AC provider serving Wesley Chapel and east Pasco County.</p>
<p>{tel_link()} <a class="btn alt" href="/contact/">Send a request</a></p>
<ul class="chips"><li>Wesley Chapel &amp; Pasco County</li><li>Central AC, heat pumps &amp; mini-splits</li><li>Repair, replacement &amp; installation</li><li>Independent local providers</li></ul>
</div>
<div>{HERO_ART}</div>
</div></section>

<div class="wrap content">
<p class="answer"><strong>AC repair in Wesley Chapel, FL</strong> covers systems that blow warm air, leak water, freeze up, trip the breaker or won't turn on. {BRAND} is a referral service. Your call or request is connected with an independent local provider, who tests the system and explains what a repair involves.</p>

<h2>What is your AC doing?</h2>
<p>Find your symptom to see the likely cause and what to check first.</p>
<div class="tablewrap"><table>
<thead><tr><th scope="col">What you notice</th><th scope="col">Likely causes</th><th scope="col">Check first</th></tr></thead>
<tbody>
<tr><td><a href="/services/ac-not-cooling/">Runs, but the air is warm</a></td><td>Dirty filter or coil, failed capacitor, refrigerant leak, compressor fault</td><td>Thermostat on Cool, clean filter, outdoor fan spinning</td></tr>
<tr><td>Won't turn on</td><td>Tripped breaker, full drain pan, dead thermostat, failed contactor</td><td>Breaker, thermostat batteries, water in the pan</td></tr>
<tr><td>Outdoor unit hums but won't start</td><td>Failed capacitor or fan motor</td><td>Turn it off and call</td></tr>
<tr><td><a href="/services/ac-leaking-water/">Water near the air handler</a></td><td>Clogged condensate drain, cracked pan, melting ice</td><td>Turn it off and soak up the water</td></tr>
<tr><td>Ice on the copper line or coil</td><td>Low airflow or low refrigerant</td><td>Cooling off, fan on, let it thaw</td></tr>
<tr><td>Cool but clammy rooms</td><td>Oversized system, short cycles, fan set to On</td><td>Set the fan to Auto</td></tr>
<tr><td>Breaker trips again and again</td><td>Shorted wiring, failing compressor or motor</td><td>Leave it off and call</td></tr>
</tbody></table></div>
<p>Not cooling at all in hot weather? Read <a href="/services/emergency-ac-repair/">emergency AC repair in Wesley Chapel</a>. If the system also heats your home, see <a href="/services/heat-pump-repair/">heat pump repair</a>.</p>
{cta_box("AC blowing warm air?", "Call to reach a local provider who can test the system and explain the repair.")}

<h2>How to get AC repair in Wesley Chapel, FL</h2>
<p>{BRAND} does not send its own crews. It connects homeowners with independent providers who work in the area.</p>
<ol class="steps">
<li><strong>Call or send a request.</strong> Say what the system is doing, how old it is and where the indoor unit sits.</li>
<li><strong>Get connected.</strong> Your request goes to a participating provider who covers your ZIP code.</li>
<li><strong>The provider tests the system.</strong> Expect checks of airflow, the capacitor, electrical parts, refrigerant pressures, the coil and the drain.</li>
<li><strong>Review the findings in writing.</strong> Ask which part failed, why it failed and what the repair costs before work starts.</li>
</ol>

<h2>Common AC repairs, explained</h2>
<h3>Capacitor and contactor</h3>
<p>The capacitor gives the compressor and fan motors the push they need to start. The contactor is the switch that sends them power. A humming outdoor unit with a still fan often points to the capacitor. It can hold a charge with the power off, so it isn't a DIY job. Read about <a href="/services/ac-capacitor-replacement/">AC capacitor replacement</a>.</p>
<h3>Clogged condensate drain</h3>
<p>Your AC pulls water out of humid air. Algae can block the line that drains it. The ENERGY STAR checklist warns that {ext(U["estar"], "a plugged drain can cause water damage and raise indoor humidity")}. <a href="/services/ac-leaking-water/">AC water leak repair</a> clears the line, checks the trap and tests the float switch.</p>
{DRAIN_ART}
<h3>Refrigerant leak</h3>
<p>Refrigerant isn't used up like fuel. If the level is low, it leaked. The EPA tells homeowners to ask for {ext(U["epahome"], "leaks to be found and repaired instead of topped off")}. Federal law also {ext(U["epa608"], "bans venting refrigerant on purpose")}, so this work needs a technician with EPA Section 608 credentials. See how <a href="/services/ac-refrigerant-leak/">refrigerant leak repair</a> works.</p>
<h3>Frozen or dirty coil</h3>
<p>The indoor coil freezes when too little warm air crosses it or when refrigerant is low. Thawing the ice alone won't solve it. Follow the steps for a <a href="/services/frozen-ac-coil/">frozen AC coil</a>.</p>
<h3>Blower or fan motor</h3>
<p>Weak airflow, a burning smell or a squeal can mean a failing motor. A weak capacitor can look the same, so it should be tested first.</p>
<h3>Leaking ducts</h3>
<p>One hot room is often a duct problem. The Department of Energy says {ext(U["doe101"], "air lost through ducts accounts for about 30 percent of a cooling system's energy use")}.</p>

<h2>Why Wesley Chapel is hard on air conditioners</h2>
<p>Wesley Chapel grew from about 44,000 people in 2010 to {ext(U["census"], "64,866 in the 2020 Census")}. That growth shapes the repairs people need here.</p>
<ul>
<li><strong>Builder systems reach the same age together.</strong> Homes in a subdivision were often built within a few years, with similar equipment. Early 2000s homes may be on a second system. Newer homes in <a href="/locations/epperson-watergrass-chapel-pines/">Epperson and Watergrass</a> may still have parts coverage, so check first.</li>
<li><strong>Long, humid cooling seasons.</strong> Humidity fills drain lines and feeds algae. The EPA advises keeping {ext(U["epamold"], "indoor humidity below 60 percent")} to limit mold.</li>
<li><strong>Missed upkeep.</strong> A yearly <a href="/services/ac-maintenance/">AC maintenance visit</a> catches weak parts and slow drains before the hottest weeks.</li>
<li><strong>Summer storms.</strong> Power surges and brief outages can damage capacitors, contactors and control boards.</li>
<li><strong>Hot attics.</strong> Ducts, and sometimes the air handler, sit in the hottest part of the house.</li>
</ul>
{cta_box("Water around the indoor unit?", "Turn the system off, then call to be connected with a local AC provider.")}

<h2>What affects the cost of AC repair</h2>
<ul>
<li><strong>The part:</strong> a capacitor or drain clearing costs far less than a coil or compressor.</li>
<li><strong>Refrigerant type and amount:</strong> older refrigerants cost more as supplies shrink.</li>
<li><strong>Warranty:</strong> a part may be covered while labor is not. Registration can change the length.</li>
<li><strong>Access:</strong> attic units take longer to reach than garage or closet units.</li>
<li><strong>Timing:</strong> ask whether an evening, weekend or diagnostic charge applies.</li>
</ul>
<p>Get the diagnosis, parts, labor and warranty in writing. If the repair is large, compare it with <a href="/services/ac-replacement/">the cost and benefits of AC replacement</a>.</p>

<h2>AC repair, permits and licensing in Pasco County</h2>
<p>Wesley Chapel is unincorporated, so Pasco County handles its permits. The county exempts {ext(U["permits"], "repair of existing air conditioning equipment")} but requires a permit for mechanical work. Its site warns that after-the-fact permits cost double the usual fee, plus a fine of at least $50.</p>
<p>Florida licenses {ext(U["cilb"], "Class A and Class B air conditioning contractors")}. Class B is limited to 25 tons of cooling, which covers ordinary homes. Check any contractor on the {ext(U["dbpr"], "state license search")} before you sign.</p>

<h2>Other AC services in Wesley Chapel</h2>
<div class="cards">{svc_cards}</div>
<p>See <a href="/services/">all air conditioning services</a>. For a garage or addition, start with <a href="/services/ac-installation/">AC installation</a>.</p>

<h2>Areas served around Wesley Chapel</h2>
<ul class="areas">{areas}</ul>

{faq_html(FAQS, "AC repair questions")}

<section class="sources"><h2>Sources</h2><ul>{sources}</ul>
<p class="reviewed">Last reviewed {LAST_REVIEWED}. This page is general information, not professional HVAC, electrical or legal advice. Read the <a href="/editorial-policy/">editorial policy</a>.</p></section>
</div>
"""


def schema():
    about = [{"@id": BIZ_ID}, thing("Air conditioning", "https://en.wikipedia.org/wiki/Air_conditioning")]
    mentions = [thing("Wesley Chapel, Florida", "https://en.wikipedia.org/wiki/Wesley_Chapel,_Florida"),
                thing("Pasco County, Florida", "https://en.wikipedia.org/wiki/Pasco_County,_Florida"),
                thing("Refrigerant", "https://en.wikipedia.org/wiki/Refrigerant"),
                thing("Heat pump", "https://en.wikipedia.org/wiki/Heat_pump")]
    svc = {"@type": "Service", "@id": DOMAIN + "/#service", "name": "AC Repair in Wesley Chapel, FL",
           "serviceType": "Air conditioning repair", "provider": {"@id": BIZ_ID}, "areaServed": area_nodes(), "url": DOMAIN + "/"}
    return [org_node(), website_node(), business_node(), svc,
            webpage_node(URL, TITLE, DESC, about=about, mentions=mentions, citation=[u for _, u in SOURCES]),
            faq_node(URL, FAQS)]
