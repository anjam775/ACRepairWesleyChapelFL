"""Services hub, about, contact, trust and legal pages, thank-you and 404."""
from common import *  # noqa: F401,F403

SITE_HOST = "acrepairwesleychapelfl.us"


def simple(url, title, desc, h1, inner, trail, page_type="WebPage", extra_nodes=None, robots="index,follow"):
    nodes = [org_node(), website_node(), webpage_node(url, title, desc, page_type=page_type)]
    nodes += extra_nodes or []
    return dict(url=url, title=title, description=desc, trail=trail, robots=robots,
                h_body=f'<div class="wrap content narrow"><h1>{esc(h1)}</h1>{inner}</div>',
                schema_nodes=nodes)


# ---------------- Services hub ----------------
def services_hub():
    url = "/services/"
    title = "AC Services in Wesley Chapel, FL | Cooling Pros"
    desc = ("AC services in Wesley Chapel, FL: repair, maintenance, leaks, frozen coils, replacement, installation "
            "and heat pumps, with help choosing the right one.")
    cards = '<a class="card" href="/"><h3>AC Repair</h3><p>Warm air, leaks, frozen coils and units that won\'t start.</p><span class="more">AC repair in Wesley Chapel</span></a>' + "".join(
        f'<a class="card" href="/services/{s}/"><h3>{esc(n)}</h3><p>{esc(d)}</p><span class="more">{esc(n)} in Wesley Chapel</span></a>'
        for s, n, d in SERVICES)
    inner = f"""<p class="lead">Each page below covers one kind of AC problem or project in Wesley Chapel and east Pasco County. Calls and requests are connected with independent local providers.</p>
<h2>Air conditioning services in Wesley Chapel, FL</h2>
<div class="cards">{cards}</div>
<h2>Which page do you need?</h2>
<ul class="checks">
<li><strong>The AC runs but something is wrong:</strong> start with <a href="/">AC repair in Wesley Chapel</a> and match your symptom.</li>
<li><strong>No cooling in dangerous heat, water through a ceiling or a burning smell:</strong> go to <a href="/services/emergency-ac-repair/">emergency AC repair</a>.</li>
<li><strong>It runs, but the house stays warm:</strong> work through <a href="/services/ac-not-cooling/">AC not cooling</a>.</li>
<li><strong>There is a puddle or a ceiling stain:</strong> see <a href="/services/ac-leaking-water/">AC leaking water</a>.</li>
<li><strong>You can see ice:</strong> follow the thaw steps for a <a href="/services/frozen-ac-coil/">frozen AC coil</a>.</li>
<li><strong>It was topped off and is low again:</strong> read about <a href="/services/ac-refrigerant-leak/">refrigerant leaks</a>.</li>
<li><strong>The outdoor unit hums but won't start:</strong> it may need a <a href="/services/ac-capacitor-replacement/">new capacitor</a>.</li>
<li><strong>Nothing is wrong yet:</strong> plan a spring <a href="/services/ac-maintenance/">AC tune-up</a>.</li>
<li><strong>An old system with a large repair quote:</strong> compare your options on <a href="/services/ac-replacement/">AC replacement</a>.</li>
<li><strong>A garage, addition or new home with no cooling yet:</strong> read <a href="/services/ac-installation/">AC installation</a>.</li>
<li><strong>The same unit heats and cools, and one mode has failed:</strong> see <a href="/services/heat-pump-repair/">heat pump repair</a>.</li>
</ul>
<h2>Before any work starts</h2>
<p>Look up the contractor on the {ext(U["dbpr"], "Florida DBPR license search")}. Get the diagnosis, parts, labor and warranty in writing. {ext(U["permits"], "Pasco County exempts AC repairs from permits")}, but it requires them for mechanical work such as change-outs and new systems.</p>
{cta_box("Not sure which service you need?", "Call and describe what is happening. Your call is connected with a local provider.")}"""
    items = [{"@type": "ListItem", "position": 1, "url": DOMAIN + "/", "name": "AC Repair"}] + [
        {"@type": "ListItem", "position": i + 2, "url": f"{DOMAIN}/services/{s}/", "name": n}
        for i, (s, n, _) in enumerate(SERVICES)]
    return simple(url, title, desc, "AC Services in Wesley Chapel, FL", inner,
                  [("Services", url)], page_type="CollectionPage",
                  extra_nodes=[{"@type": "ItemList", "@id": DOMAIN + url + "#list", "itemListElement": items}])


# ---------------- About ----------------
def about():
    url = "/about/"
    title = "About Wesley Chapel Cooling Pros | AC Referrals"
    desc = ("About Wesley Chapel Cooling Pros, a referral service that connects Wesley Chapel, FL homeowners with "
            "independent local AC providers.")
    inner = f"""<p class="lead">{BRAND} helps people in Wesley Chapel and east Pasco County reach local AC help with one call or one short request.</p>
<h2>What {BRAND} is</h2>
<p>{BRAND} is a referral service run by {OWNER}. It does not employ technicians, does not hold a contractor license and does not perform any work itself. When you call or send a request, it may be connected to an independent, participating local provider who serves your area. That provider is responsible for its own license, insurance, pricing and work.</p>
<h2>Why this site exists</h2>
<p>Search results for AC help are mostly directories and companies that cover all of Tampa Bay. This site covers one problem, home cooling, in one place. It explains what fails, what you can check safely, what Pasco County requires and which questions to ask, so you can talk with a provider with more confidence.</p>
<h2>How the content is written</h2>
<p>Pages are researched from primary sources such as Pasco County, the {ext(U["cilb"], "Florida Department of Business and Professional Regulation")}, the Department of Energy, ENERGY STAR and the EPA. Each service page lists its sources. Prices are never invented, and the site does not publish reviews or ratings it cannot verify. Read the <a href="/editorial-policy/">editorial policy</a>.</p>
<h2>Areas covered</h2>
<p>Wesley Chapel ZIP codes 33543, 33544 and 33545, including Meadow Pointe, Seven Oaks, Wiregrass Ranch, Saddlebrook, Lexington Oaks, Quail Hollow, Epperson and Watergrass, plus <a href="/locations/zephyrhills/">Zephyrhills</a>, <a href="/locations/lutz/">Lutz</a>, <a href="/locations/land-o-lakes/">Land O' Lakes</a> and <a href="/locations/dade-city/">Dade City</a>. See <a href="/locations/">all areas served</a>.</p>
<h2>How to reach {BRAND}</h2>
<p>Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or use the <a href="/contact/">contact form</a>. Read the <a href="/disclaimer/">disclaimer</a> to see how referrals work.</p>"""
    node = {"@type": "AboutPage", "@id": DOMAIN + url + "#webpage", "url": DOMAIN + url, "name": title,
            "description": desc, "isPartOf": {"@id": SITE_ID}, "about": {"@id": ORG_ID}, "inLanguage": "en-US"}
    d = simple(url, title, desc, f"About {BRAND}", inner, [("About", url)])
    d["schema_nodes"] = [org_node(), website_node(), node]
    return d


# ---------------- Contact ----------------
def contact():
    url = "/contact/"
    title = "Contact Wesley Chapel Cooling Pros | AC Help"
    desc = (f"Contact Wesley Chapel Cooling Pros. Call {PHONE_DISPLAY} or send a request to reach "
            "an independent local AC provider in Wesley Chapel, FL.")
    options = '<option value="AC Repair">AC Repair</option>' + "".join(f'<option value="{esc(n)}">{esc(n)}</option>' for _, n, _ in SERVICES)
    inner = f"""<p class="lead">Call for the quickest connection, or send a short request and a local provider can follow up.</p>
<p class="bigtel"><a href="tel:{PHONE_TEL}">{ICON_PHONE} {PHONE_DISPLAY}</a></p>

<h2>Send a request</h2>
<form class="lead-form" id="lead-form" action="/api/lead" method="post" novalidate>
<div class="frow"><label for="f-name">Name</label><input id="f-name" name="name" type="text" autocomplete="name" required maxlength="80"></div>
<div class="frow"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required inputmode="tel" maxlength="20"></div>
<div class="frow"><label for="f-zip">ZIP code</label><input id="f-zip" name="zip" type="text" inputmode="numeric" pattern="[0-9]{{5}}" required maxlength="5"></div>
<div class="frow"><label for="f-service">What do you need?</label><select id="f-service" name="service" required>
<option value="">Choose one</option>{options}<option value="Not sure">Not sure</option></select></div>
<div class="frow"><label for="f-msg">What is happening? <span class="opt">(optional)</span></label><textarea id="f-msg" name="message" rows="4" maxlength="1500"></textarea></div>
<div class="hp" aria-hidden="true"><label for="f-company">Company</label><input id="f-company" name="company" type="text" tabindex="-1" autocomplete="off"></div>
<div class="frow check"><input id="f-consent" name="consent" type="checkbox" value="yes" required>
<label for="f-consent">I agree that {BRAND} and a participating local provider may call or text me at the number above about this request. Consent is not a condition of any purchase. Message and data rates may apply.</label></div>
<button class="btn" type="submit">Send request</button>
<p class="fstatus" id="f-status" role="status" aria-live="polite"></p>
</form>
<p class="small">Requests are shared with an independent local provider, as described in the <a href="/privacy-policy/">privacy policy</a>.</p>

<h2>What to have ready</h2>
<ul class="checks">
<li>Your address or subdivision, and your ZIP code</li>
<li>What is happening: warm air, a leak, ice, a noise, a smell or no power</li>
<li>The brand and age from the label on the outdoor unit, if you can see it</li>
<li>Where the indoor unit is: garage, closet or attic</li>
<li>Whether the same system heats the house</li>
<li>Any parts warranty paperwork</li>
</ul>
<h2>If the unit smells of burning, or someone is ill from the heat</h2>
<p>Turn the system off at the breaker if it is safe, leave the house if you see smoke, and call 911. Confusion, fainting or hot skin can mean heat stroke, which is a medical emergency. For other urgent steps, see <a href="/services/emergency-ac-repair/">emergency AC repair in Wesley Chapel</a>.</p>
<h2>About referrals</h2>
<p>{BRAND} is a referral service. Calls and requests may be connected to independent, participating local providers, and calls may be recorded for quality and training. See the <a href="/disclaimer/">disclaimer</a> and <a href="/privacy-policy/">privacy policy</a>.</p>"""
    node = {"@type": "ContactPage", "@id": DOMAIN + url + "#webpage", "url": DOMAIN + url, "name": title,
            "description": desc, "isPartOf": {"@id": SITE_ID}, "about": {"@id": ORG_ID}, "inLanguage": "en-US"}
    d = simple(url, title, desc, f"Contact {BRAND}", inner, [("Contact", url)])
    d["schema_nodes"] = [org_node(), website_node(), node]
    return d


def thank_you():
    url = "/thank-you/"
    title = "Request Received | Wesley Chapel Cooling Pros"
    desc = "Your AC request was received and is being shared with an independent local provider."
    inner = f"""<p class="lead">Thank you. Your request was received.</p>
<p>It is being shared with an independent local AC provider serving your area, who may call or text you at the number you gave. For a quicker connection, call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>
<ul><li><a href="/">AC repair in Wesley Chapel (home)</a></li><li><a href="/services/">All AC services</a></li><li><a href="/services/emergency-ac-repair/">What to do while you wait in the heat</a></li></ul>"""
    return simple(url, title, desc, "Request received", inner, None, robots="noindex,follow")


# ---------------- Disclaimer ----------------
def disclaimer():
    url = "/disclaimer/"
    title = "Disclaimer | Wesley Chapel Cooling Pros"
    desc = ("How Wesley Chapel Cooling Pros works as a referral service, how calls and requests are handled and "
            "recorded, and what the site covers.")
    inner = f"""<p class="doc">Document: Referral and website disclaimer for {BRAND}, {SITE_HOST}, operated by {OWNER}. Last updated {LAST_REVIEWED}.</p>
<h2>Referral service</h2>
<p>{BRAND} is a referral service and does not perform air conditioning, heating, electrical or any other construction work. {BRAND} is not a contractor and does not employ technicians or contractors.</p>
<h2>How calls and requests are connected</h2>
<p>Calls placed through this website, and requests sent through its contact form, may be connected to independent, participating local service providers. {BRAND} does not guarantee that a provider will be available for every request, location or time, and does not guarantee any outcome.</p>
<h2>Call recording</h2>
<p>Calls may be recorded for quality and training. Florida law ({ext('https://m.flsenate.gov/statutes/934.03', 'Florida Statutes § 934.03')}) requires the consent of everyone on a call before it is recorded. Callers are told when a call may be recorded, and staying on the line after that notice is treated as consent. If you do not want to be recorded, end the call and use the contact form instead.</p>
<h2>Providers are independent</h2>
<p>Each provider is solely responsible for its own licenses, insurance, permits, pricing, estimates, warranties, scheduling and work. {BRAND} does not supervise or control providers' work. Before hiring anyone, check the contractor's license on the {ext(U['dbpr'], 'Florida DBPR license search')} and get a written estimate.</p>
<h2>Compensation</h2>
<p>{BRAND} may be compensated when calls or requests are connected to providers. This does not add a separate charge to the caller from {BRAND}.</p>
<h2>Information on this website</h2>
<p>Content on this website is general information about air conditioning, heating and related rules. It is not professional HVAC, electrical, legal, insurance or financial advice. Every home is different, and laws, codes and utility programs change, so check current requirements with Pasco County, your utility or a qualified professional.</p>
<h2>Safety</h2>
<p>Air conditioners and heat pumps involve high voltage, stored electrical charge, moving parts and pressurized refrigerant. If you see smoke or smell burning, leave the building and call 911 from outside. Do not attempt repairs you are not qualified to make.</p>
<h2>No endorsements</h2>
<p>Mention of an agency, standard, brand, product or method does not imply endorsement. Links to third-party websites are provided for convenience, and {BRAND} is not responsible for their content.</p>
<h2>Questions</h2>
<p>Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or use the <a href="/contact/">contact form</a>.</p>"""
    return simple(url, title, desc, "Disclaimer", inner, [("Disclaimer", url)])


# ---------------- Editorial policy ----------------
def editorial():
    url = "/editorial-policy/"
    title = "Editorial Policy | Wesley Chapel Cooling Pros"
    desc = ("How Wesley Chapel Cooling Pros researches, writes, fact-checks and updates its AC guides "
            "for Wesley Chapel, FL, and how to report an error.")
    inner = f"""<p class="doc">Document: Editorial policy for {BRAND} content, published by {OWNER}. Last updated {LAST_REVIEWED}.</p>
<h2>Who writes the content</h2>
<p>Content on this site is written and edited for {BRAND}, under the direction of {OWNER}, to help Wesley Chapel homeowners understand their cooling systems and the choices they face. It is written in plain language for homeowners, renters, landlords and small business owners.</p>
<h2>How content is researched</h2>
<ul>
<li>Primary sources first: Pasco County (building and permit pages), the Florida DBPR, Florida Statutes, the EPA, the Department of Energy, ENERGY STAR, the CDC and utility rebate programs.</li>
<li>Local facts such as zip codes, neighborhoods, population and permit rules are checked against public records and government data before they are published.</li>
<li>Keyword and search data come from Semrush and are used only to decide which questions to answer.</li>
</ul>
<h2>Fact-checking</h2>
<p>Statistics, legal references and technical claims are checked against their sources, and service pages list those sources. When a claim cannot be verified, it is removed.</p>
<h2>What this site does not do</h2>
<ul>
<li>No invented prices, response times, ratings, reviews, testimonials, awards or credentials.</li>
<li>No claims that {BRAND} performs work, holds contractor licenses or employs technicians. It is a referral service.</li>
<li>No legal, insurance or safety advice beyond pointing readers to the right agency, utility or professional.</li>
</ul>
<h2>Review cycle</h2>
<p>Pages are reviewed at least once a year and whenever a cited law, code, rebate or source changes. Each service page shows a "Last reviewed" date.</p>
<h2>Referral disclosure</h2>
<p>{BRAND} may be compensated when calls or requests are connected to independent local providers. This does not change which facts are reported. See the <a href="/disclaimer/">disclaimer</a>.</p>
<h2>Reporting an error</h2>
<p>If you find a mistake or an outdated fact, call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or use the <a href="/contact/">contact form</a> and say you are reporting a website correction. Confirmed errors are fixed and the page's review date is updated.</p>"""
    return simple(url, title, desc, "Editorial Policy", inner, [("Editorial policy", url)])


# ---------------- Privacy ----------------
def privacy():
    url = "/privacy-policy/"
    title = "Privacy Policy | Wesley Chapel Cooling Pros"
    desc = ("How Wesley Chapel Cooling Pros collects, uses, shares and protects information from website visitors, "
            "callers and contact form requests in Florida.")
    inner = f"""<p class="doc">Document: Privacy policy for {SITE_HOST}, operated by {OWNER} as {BRAND}. Effective {LAST_REVIEWED}.</p>
<h2>Information collected</h2>
<ul>
<li><strong>Calls:</strong> the phone number you call from, the time and length of the call, and what you say about your home and the problem. Calls may be recorded for quality and training.</li>
<li><strong>Contact form:</strong> your name, phone number, ZIP code, the service you choose, anything you write in the message box, and the time of the request.</li>
<li><strong>Website use:</strong> basic technical data such as browser type, pages viewed and approximate region, collected in aggregate to understand how the site is used. The site does not use advertising cookies.</li>
</ul>
<p>The site does not ask you to create an account and does not ask for payment information.</p>
<h2>How information is used</h2>
<ul>
<li>To connect your call or request with an independent local service provider who can help.</li>
<li>To contact you about your request by phone or text, if you agreed to that on the form.</li>
<li>To check call quality, for training and to resolve complaints.</li>
<li>To keep the website working, secure and useful, including blocking spam submissions.</li>
</ul>
<h2>Sharing</h2>
<p>Call and request details are shared with the independent provider or referral partner your request is connected to. They are also shared with the vendors that process calls and deliver form requests by email for {BRAND}. Information may also be disclosed if the law requires it. {BRAND} does not sell personal information for money, though referrals may be compensated as described in the <a href="/disclaimer/">disclaimer</a>.</p>
<h2>Calls, texts and consent</h2>
<p>Florida law ({ext('https://m.flsenate.gov/statutes/934.03', '§ 934.03')}) requires every party's consent to record a call, so callers are told when a call may be recorded and can end the call if they do not agree. If you agree on the contact form to be called or texted about your request, you can stop texts by replying STOP and ask not to be called by saying so on any call. The Florida Telephone Solicitation Act (§ 501.059) and federal calling rules also apply.</p>
<h2>Your choices</h2>
<p>The Florida Digital Bill of Rights (§ 501.701 and following) mainly covers very large companies, and {BRAND} is not one of them. Even so, you may ask {BRAND} what personal information it holds about you, ask for it to be corrected or deleted, and ask that it not be shared for further referrals. Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or use the <a href="/contact/">contact form</a> to make a request. You will not be treated differently for making one.</p>
<h2>Security and breach notice</h2>
<p>Reasonable safeguards are used to protect information. If a security breach involving personal information occurs, affected Florida residents will be notified as required by the Florida Information Protection Act ({ext('https://m.flsenate.gov/Statutes/501.171', '§ 501.171')}), no later than 30 days after a breach is determined, unless the law allows a delay. The Florida Department of Legal Affairs is also notified when 500 or more people in Florida are affected, and consumer reporting agencies when more than 1,000 people must be notified.</p>
<h2>Retention</h2>
<p>Call records, recordings and form requests are kept only as long as needed for the purposes above or as the law requires, then deleted.</p>
<h2>Children</h2>
<p>This site is meant for adults and does not knowingly collect information from children under 16.</p>
<h2>Changes</h2>
<p>This policy may be updated. The effective date above shows the latest version.</p>
<h2>Contact</h2>
<p>Questions about privacy: call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or use the <a href="/contact/">contact form</a>.</p>"""
    return simple(url, title, desc, "Privacy Policy", inner, [("Privacy policy", url)])


# ---------------- Terms ----------------
def terms():
    url = "/terms/"
    title = "Terms of Use | Wesley Chapel Cooling Pros"
    desc = ("Terms of use for the Wesley Chapel Cooling Pros website and referral service, including limits of "
            "liability and governing Florida law.")
    inner = f"""<p class="doc">Document: Terms of use for {SITE_HOST} and the {BRAND} referral service, operated by {OWNER}. Effective {LAST_REVIEWED}.</p>
<h2>Acceptance</h2>
<p>By using this website, sending a request or calling the number on it, you agree to these terms. If you do not agree, please do not use the site or the service.</p>
<h2>The service</h2>
<p>{BRAND} is a free-to-use referral service that may connect callers and form users with independent, participating local service providers. {BRAND} is not a party to any agreement between you and a provider and does not perform, supervise or guarantee any work.</p>
<h2>Your choices</h2>
<p>You are free to accept or decline any provider, estimate or recommendation. Check the provider's Florida contractor license on the {ext(U['dbpr'], 'DBPR website')}, its insurance and written estimate before agreeing to work.</p>
<h2>Information you send</h2>
<p>You agree to give accurate information in calls and requests, and to use only a phone number you are allowed to use. Do not send requests for someone else without their permission.</p>
<h2>Website content</h2>
<p>Content is general information and may not fit your situation. It is not professional, legal, insurance or safety advice. Content may change without notice.</p>
<h2>Acceptable use</h2>
<p>Do not misuse the site: no attempts to disrupt it, scrape it at scale, send automated or false requests, or use it for unlawful purposes. Do not place calls that are fraudulent or harassing.</p>
<h2>Intellectual property</h2>
<p>Site text, graphics and design belong to {BRAND} unless noted. You may share links and short quotes with attribution.</p>
<h2>Disclaimer of warranties</h2>
<p>The site and the referral service are provided "as is" without warranties of any kind, to the extent the law allows.</p>
<h2>Limitation of liability</h2>
<p>To the fullest extent allowed by Florida law, {BRAND} and {OWNER} are not liable for the acts, omissions, pricing or work of any provider, or for indirect or consequential damages arising from use of the site or the service.</p>
<h2>Governing law</h2>
<p>These terms are governed by the laws of the State of Florida. Disputes will be handled in the courts of Pasco County, Florida, unless the law requires otherwise.</p>
<h2>Changes</h2>
<p>These terms may be updated. The effective date shows the latest version.</p>
<h2>Contact</h2>
<p>Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or use the <a href="/contact/">contact form</a>.</p>"""
    return simple(url, title, desc, "Terms of Use", inner, [("Terms", url)])


# ---------------- Accessibility ----------------
def accessibility():
    url = "/accessibility/"
    title = "Accessibility Statement | Wesley Chapel Cooling Pros"
    desc = ("Wesley Chapel Cooling Pros aims to meet WCAG 2.1 AA. Read what has been done to make the site "
            "accessible and how to report a barrier.")
    inner = f"""<p class="doc">Document: Accessibility statement for {SITE_HOST}, maintained by {OWNER}. Last updated {LAST_REVIEWED}.</p>
<h2>Commitment</h2>
<p>{BRAND} wants everyone, including people who use screen readers, keyboards, magnification or voice control, to be able to use this website. The target is the Web Content Accessibility Guidelines (WCAG) 2.1, Level AA.</p>
<h2>What has been done</h2>
<ul>
<li>Text and buttons meet a color contrast ratio of at least 4.5:1.</li>
<li>Pages use headings in order, landmarks and a skip-to-content link.</li>
<li>Every illustration has a text alternative or is marked as decorative.</li>
<li>All features, including the contact form, work with a keyboard and show a visible focus outline.</li>
<li>Every form field has a visible label, and form messages are announced to screen readers.</li>
<li>Pages reflow on small screens without horizontal scrolling.</li>
<li>Phone numbers are tap-to-call links.</li>
</ul>
<h2>Known limits</h2>
<p>Linked third-party websites, such as government and utility sources, are outside {BRAND}'s control and may not meet the same standard.</p>
<h2>Report a barrier</h2>
<p>If something on the site is hard to use, call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or use the <a href="/contact/">contact form</a> and describe the page and the problem. Reported barriers are reviewed and fixed where possible, and the information you need can be given by phone in the meantime.</p>"""
    return simple(url, title, desc, "Accessibility Statement", inner, [("Accessibility", url)])


def not_found():
    url = "/404.html"
    title = "Page Not Found | Wesley Chapel Cooling Pros"
    desc = "The page you were looking for could not be found. Find AC services in Wesley Chapel, FL."
    inner = f"""<p class="lead">That page could not be found. It may have moved.</p>
<ul><li><a href="/">AC repair in Wesley Chapel, FL (home)</a></li><li><a href="/services/">All AC services</a></li>
<li><a href="/services/emergency-ac-repair/">Emergency AC repair</a></li><li><a href="/locations/">Areas served</a></li><li><a href="/contact/">Contact</a></li></ul>
<p>Or call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>"""
    return simple(url, title, desc, "Page not found", inner, None, robots="noindex,follow")


ALL = [services_hub, about, contact, thank_you, disclaimer, editorial, privacy, terms, accessibility, not_found]
