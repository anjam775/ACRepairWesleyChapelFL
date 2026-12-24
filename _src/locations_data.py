"""Location page content. Each page is written from local research, not from a template swap."""
from common import U, ext

ZQ = "https://www.point2homes.com/US/Neighborhood/FL/Zephyrhills/Greater-Zephyrhills-Demographics.html"
ZN = "https://lakerlutznews.com/pace-of-growth-quickens-in-zephyrhills/"
DP = "https://dadecityfl.gov/our_government/departments/building_department/building_permit_requirements.php"
SA = "https://www.sanantonioflorida.org/building-permits"
HC = "https://hcfl.gov/businesses/permits-and-records/permits/work-exempt-from-permits"
IF = "https://ask.ifas.ufl.edu/publication/HE887"
MH = "https://www.energy.gov/sites/prod/files/2016/06/f32/Moisture_Problems_in_Manufactured_Housing.pdf"
LL = "https://www.census.gov/quickfacts/landolakescdpflorida"
S_PASCO = ("Pasco County Building Construction Services", U["permits"])
S_DBPR = ("Florida DBPR: license search", U["dbpr"])
PASCO_W = ("Pasco County, Florida", "https://en.wikipedia.org/wiki/Pasco_County,_Florida")
WC_W = ("Wesley Chapel, Florida", "https://en.wikipedia.org/wiki/Wesley_Chapel,_Florida")
PASCO_N = {"@type": "AdministrativeArea", "name": "Pasco County, Florida"}
HILLS_N = {"@type": "AdministrativeArea", "name": "Hillsborough County, Florida"}


def L(s, t):
    return f'<a href="/locations/{s}/">{t}</a>'


def V(s, t):
    return f'<a href="/services/{s}/">{t}</a>'


A, B, C = "meadow-pointe-wiregrass-ranch-saddlebrook", "seven-oaks-lexington-oaks-quail-hollow", "epperson-watergrass-chapel-pines"

P33543 = {
    "slug": A, "short": "Meadow Pointe, Wiregrass Ranch & Saddlebrook",
    "title": "AC Repair Meadow Pointe & Wiregrass Ranch | Cooling Pros",
    "desc": "AC repair in Meadow Pointe, Wiregrass Ranch and Saddlebrook, 33543: aging systems, resort condos, new builds and local permit rules.",
    "h1": "AC Repair in Meadow Pointe, Wiregrass Ranch & Saddlebrook",
    "card": "1990s subdivisions, resort condos and new townhomes in south Wesley Chapel.",
    "lead": "ZIP code 33543 holds three very different kinds of home, from golf condos to townhomes finished last year. One call connects you with an independent local AC provider for any of them.",
    "chips": ["ZIP 33543", "Condos, townhomes & houses", "Pasco County", "Independent local providers"],
    "quick": "AC repair in Meadow Pointe, Wiregrass Ranch and Saddlebrook depends on the age of the home. Meadow Pointe systems are often a second or third set, Saddlebrook condos add association rules and tight access, and Wiregrass Ranch homes may still have warranty cover. Know which group you're in before you approve a repair.",
    "why_h": "Three communities, three kinds of AC problem",
    "why_intro": "<p>These neighborhoods sit south of State Road 54, around Bruce B. Downs Boulevard and The Shops at Wiregrass. They share a ZIP code and not much else.</p>",
    "why": [
        ("Meadow Pointe: built in waves since 1992", f'Local guides date {ext("https://wesleychapelcommunity.com/neighborhoods/meadow-pointe", "Meadow Pointe to 1992")}, and later sections went up over many years. In the early villages, the ducts can be the original ones even if the AC has been replaced twice. New equipment on tired ducts often explains a house that never feels even.'),
        ("Saddlebrook: resort condos and golf homes", f'Property records put the typical {ext("https://movewithmomentum.com/home-value/saddlebrook-unrec-wesley-chapel", "Saddlebrook home at about 1982")}. Condo air handlers sit in small closets, and outdoor units may stand together in a shared area. Check that the unit being serviced is yours.'),
        ("Wiregrass Ranch: new and still growing", f'Townhomes such as {ext("https://www.homesbymarco.com/cities/wesley-chapel-fl/subdivisions", "Arbors at Wiregrass Ranch, built from 2016")} share walls and often have narrow side yards. Equipment is young, so faults lean toward installation, drainage and settings rather than wear.')],
    "problems": [
        ("Rooms far from the unit stay warm", "Early Meadow Pointe villages", V("ac-not-cooling", "Airflow and duct testing")),
        ("Water from a closet unit", "Saddlebrook condos and villas", V("ac-leaking-water", "Drain clearing and a float switch test")),
        ("Leak into a neighbor's wall", "Wiregrass townhomes", "Turn it off, tell the association, then fix the drain"),
        ("System fails its first summer", "Homes under two years old", "Builder or maker warranty claim first"),
        ("Hum with no start", "Units on hot south walls", V("ac-capacitor-replacement", "Capacitor test"))],
    "tips_h": "Before the provider arrives in 33543",
    "tips": ["Give the gate code and the village name, since several communities have separate entrances", "In a condo, ask the association who owns the roof space, the drain riser and the outdoor pad", "Find your closing papers if the home is new; the AC installer is usually listed", "Check whether your street parks visitors, because a service van needs room", "Mention a second-floor air handler, which changes the tools needed"],
    "topic_h": "Condo and HOA rules that affect AC work",
    "topic": f"""<p>In a condo or villa, you may own the AC but not the wall, roof or slab it touches. Replacing it can need written approval, a certificate from the contractor or set work hours. Ask early, because approval can take longer than the job.</p>
<p>For houses, an HOA usually cares about where the outdoor unit sits and how it's screened. Leave space for air around any fence or hedge. A tightly boxed condenser runs hot.</p>
<p>Repairs don't need a county permit, but {ext(U["permits"], "Pasco County requires one for mechanical work")} such as a change-out. HOA approval doesn't replace it. If your system is near the end, compare options on the {V("ac-replacement", "AC replacement page")}.</p>""",
    "cta": ("AC trouble in 33543?", "Call to be connected with a provider who covers Meadow Pointe, Wiregrass Ranch and Saddlebrook."),
    "faqs": [
        ("Do you cover all of 33543?", "Requests are taken for the whole ZIP code, including Meadow Pointe, Wiregrass Ranch, Saddlebrook, Estancia and Country Walk. The provider confirms coverage for your street."),
        ("My Meadow Pointe home is from the 1990s. Should I replace the ducts?", "Have them tested before you decide. If they're crushed, leaking or badly insulated, repairs or replacement can help more than a new outdoor unit."),
        ("Who fixes the AC in a Saddlebrook condo, me or the association?", "It depends on your condo documents. Many make the owner responsible for the unit that serves only their home. Read them, or ask the manager in writing."),
        ("My Wiregrass Ranch home is new. Who do I call first?", "Start with the builder's warranty office and the installer. Use an outside provider if it's urgent, but ask first whether that affects your cover.")],
    "nearby": [B, C, "zephyrhills"],
    "sources": [("Wesley Chapel Community: Meadow Pointe", "https://wesleychapelcommunity.com/neighborhoods/meadow-pointe"), ("Homes by Marco: Wesley Chapel subdivisions and build years", "https://www.homesbymarco.com/cities/wesley-chapel-fl/subdivisions"), ("Momentum Realty: Saddlebrook property records summary", "https://movewithmomentum.com/home-value/saddlebrook-unrec-wesley-chapel"), S_PASCO, S_DBPR],
    "place": [{"@type": "Place", "name": n + ", Wesley Chapel", "containedInPlace": PASCO_N} for n in ("Meadow Pointe", "Wiregrass Ranch", "Saddlebrook")],
    "mentions": [WC_W, PASCO_W],
}

P33544 = {
    "slug": B, "short": "Seven Oaks, Lexington Oaks & Quail Hollow",
    "title": "AC Repair Seven Oaks & Lexington Oaks FL | Cooling Pros",
    "desc": "AC repair in Seven Oaks, Lexington Oaks and Quail Hollow, 33544: two-story homes, second systems, shaded lots and what to check first.",
    "h1": "AC Repair in Seven Oaks, Lexington Oaks & Quail Hollow",
    "card": "Two-story homes from the 2000s and larger, older lots west of I-75.",
    "lead": "West of I-75, most homes in 33544 are old enough for the second AC and big enough for two of them. One call connects you with an independent local provider.",
    "chips": ["ZIP 33544", "Two-story homes", "Second systems", "Independent local providers"],
    "quick": "AC repair in Seven Oaks, Lexington Oaks and Quail Hollow often involves homes from the early 2000s with upstairs air handlers, two systems or both. Typical calls are a hot second floor, a ceiling stain under an air handler and failing parts on a system past 10 years. Tell the provider which system has the fault.",
    "why_h": "What makes 33544 homes different",
    "why_intro": "<p>This side of Wesley Chapel runs along Wesley Chapel Boulevard and State Road 56, with Tampa Premium Outlets at its southern edge. Growth came early here, and the AC systems show it.</p>",
    "why": [
        ("Seven Oaks: large homes, long duct runs", f'The community district dates from 2001, and {ext("https://wesleychapelcommunity.com/neighborhoods/seven-oaks", "homes were built from 2002 through 2018")}. Many are two-story plans. Upstairs rooms collect heat from below and from the attic above, so a small airflow fault is felt there first.'),
        ("Lexington Oaks: one short building window", f'Listings date {ext("https://www.hellocondo.com/wesley-chapel-fl/community/lexington-oaks-33544", "Lexington Oaks to 2001 through 2003")}. When a whole village is the same age, its systems wear out at about the same time. If your neighbors have been replacing theirs, plan ahead instead of waiting for a July failure.'),
        ("Quail Hollow: space, trees and older layouts", "Lots are larger and shadier around the golf course and along Old Pasco Road. Shade helps the outdoor unit, but leaves, oak pollen and roots don't. Older homes may have had rooms added that the original AC was never sized to cool.")],
    "problems": [
        ("Upstairs is 5 degrees warmer", "Two-story homes in Seven Oaks", "Duct balancing, a zoning check or a separate upstairs system"),
        ("Stain below an air handler", "Second-floor closets", V("ac-leaking-water", "Stop the leak and test the safety switch")),
        ("Compressor fails at 12 to 15 years", "Lexington Oaks", V("ac-replacement", "Repair and replacement compared")),
        ("Outdoor coil packed with pollen", "Quail Hollow", V("ac-maintenance", "Coil cleaning in late spring")),
        ("Added room never cools", "Older homes with extensions", V("ac-installation", "A mini-split or a new duct run"))],
    "tips_h": "Tips for homes with two AC systems",
    "tips": ["Label each thermostat, breaker and outdoor unit so nobody tests the wrong one", "If one system fails, keep the other running and close the door between floors where you can", "Change both filters on the same day", "Don't let one system carry the whole house for weeks", "When one is replaced, ask about the age and refrigerant of the other"],
    "topic_h": "Why is the second floor so hot?",
    "topic": f"""<p>Heat rises, but that's rarely the full story. In a two-story home, look at these in order:</p>
<ol class="steps"><li><strong>Return air.</strong> A closed bedroom door can trap air if there's no return in the room.</li><li><strong>Ducts.</strong> A loose joint in the attic cools the attic.</li><li><strong>Dampers.</strong> A zone damper can stick shut without any warning on the thermostat.</li><li><strong>Insulation.</strong> Thin or moved attic insulation lets the ceiling heat up.</li><li><strong>Size.</strong> One system may simply be doing the work of two.</li></ol>
<p>The Department of Energy says {ext(U["doe101"], "leaks and losses in ducts can take about 30 percent of cooling energy")}, so test before you buy anything. If the problem is new, follow the steps for {V("ac-not-cooling", "an AC that stopped cooling")}.</p>""",
    "cta": ("Hot upstairs in Seven Oaks or Lexington Oaks?", "Call to be connected with a provider who can test airflow and ducts."),
    "faqs": [
        ("Which 33544 neighborhoods are covered?", "Seven Oaks, Lexington Oaks, Quail Hollow, Northwood, Westbrook Estates, Angus Valley and the rest of the ZIP code, subject to the provider's own service area."),
        ("Should both AC units be replaced together?", "Not always. If they're the same age and one compressor has failed, get a price for both. Doing them together can save labor, but a healthy unit can wait."),
        ("Do Seven Oaks and Lexington Oaks have rules on outdoor units?", "Both have governing associations, so check for approval or screening rules before a replacement. A like-for-like repair in the same spot is rarely an issue."),
        ("Do I need a permit to replace an AC in 33544?", "Yes, plan on one. The area is unincorporated, so the contractor applies to Pasco County. A repair to the system you have is exempt.")],
    "nearby": [A, "lutz", "land-o-lakes"],
    "sources": [("Wesley Chapel Community: Seven Oaks", "https://wesleychapelcommunity.com/neighborhoods/seven-oaks"), ("HelloCondo: Lexington Oaks build years", "https://www.hellocondo.com/wesley-chapel-fl/community/lexington-oaks-33544"), ("U.S. Department of Energy: Energy Saver 101 (PDF)", U["doe101"]), S_PASCO, S_DBPR],
    "place": [{"@type": "Place", "name": n + ", Wesley Chapel", "containedInPlace": PASCO_N} for n in ("Seven Oaks", "Lexington Oaks", "Quail Hollow")],
    "mentions": [WC_W, ("Seven Oaks, Florida", "https://en.wikipedia.org/wiki/Seven_Oaks,_Florida")],
}

P33545 = {
    "slug": C, "short": "Epperson, Watergrass & Chapel Pines",
    "title": "AC Repair Epperson & Watergrass, FL | Cooling Pros",
    "desc": "AC repair in Epperson, Watergrass, Union Park and Chapel Pines, 33545: warranty steps, new-home faults and first-summer problems.",
    "h1": "AC Repair in Epperson, Watergrass & Chapel Pines",
    "card": "Newer homes in 33545, where warranty comes before repair.",
    "lead": "In 33545, the first question isn't what broke. It's who pays. One call connects you with an independent local AC provider once you know the answer.",
    "chips": ["ZIP 33545", "New & recent homes", "Warranty questions", "Independent local providers"],
    "quick": "AC repair in Epperson, Watergrass and Chapel Pines usually starts with a warranty check, because much of 33545 was built in the last 10 to 20 years. Common faults in newer homes are clogged drains, poor airflow, low refrigerant from installation and thermostat setup errors. Chapel Pines homes are older and closer to replacement age.",
    "why_h": "New homes have AC problems too",
    "why_intro": "<p>Northeast Wesley Chapel is where building moved next. Curley Road, Overpass Road and State Road 54 frame an area that was mostly pasture a generation ago.</p>",
    "why": [
        ("Epperson: homes since 2017", f'Epperson is known for its {ext("https://www.crystal-lagoons.com/proyectos/epperson/", "man-made lagoon, opened in 2018")}. Lots are compact, and the outdoor unit often sits in a narrow side yard near the neighbor\'s. Hot air can recirculate there. Young trees give little shade, so west-facing rooms heat up fast.'),
        ("Watergrass: a wide spread of ages", f'Records show {ext("https://horizonpalmrealty.com/community/watergrass-wesley-chapel-fl", "Watergrass homes built from 2007 to 2022")}. One street may be on its second system while the next is under warranty. Don\'t rely on what a neighbor did.'),
        ("Chapel Pines and Union Park", f'{ext("https://florida.homesbymarco.com/schools/wesley-chapel-high-school-in-wesley-chapel-florida/subdivisions", "Chapel Pines dates from 2002 to 2006")}, which makes it the oldest of this group. Original systems there have done well to last this long. Union Park is newer and shares the narrow-lot layout seen in Epperson.')],
    "problems": [
        ("Drain clogs in the first two years", "Garage units in new homes", V("ac-leaking-water", "Flush, then check the slope")),
        ("House cools but feels damp", "Tightly built newer homes", "Fan on Auto, humidity settings, blower speed"),
        ("One bedroom gets no air", "Any new build", "Look for a closed damper or a crushed duct"),
        ("Ice on a nearly new system", "Epperson, Union Park", V("frozen-ac-coil", "Thaw, then a charge and airflow test")),
        ("Repeated part failures", "Chapel Pines", V("ac-replacement", "Price a replacement"))],
    "tips_h": "Warranty checklist for a newer home",
    "tips": ["Look up the serial number on the maker's website to see what cover is active", "Check whether the first owner registered the system; an unregistered unit may have a shorter term", "Read the builder's warranty for the end date on workmanship", "Report the fault in writing before anyone opens the system", "Ask what's excluded, since labor and refrigerant often are", "Keep the invoice from every visit"],
    "topic_h": "First summer in a new home: what's normal and what isn't",
    "topic": f"""<p>A new system may run for long, steady stretches on a hot day. Modern equipment is built to do that, and it helps remove moisture. A little dust from the vents in the first months is also common.</p>
<p>These aren't normal: rooms that differ by more than a few degrees, water around the unit, a breaker that trips, or indoor humidity that stays above 60 percent. The EPA gives {ext(U["epamold"], "60 percent as the upper limit to discourage mold")}. New concrete, drywall and paint also release moisture, which adds to the load at first.</p>
<p>Book a full check before the builder's cover ends. The {V("ac-maintenance", "maintenance page")} lists the readings to ask for.</p>""",
    "cta": ("New home, warm house?", "Call to be connected with a provider who works in Epperson, Watergrass and Chapel Pines."),
    "faqs": [
        ("What parts of 33545 are covered?", "Epperson, Watergrass, Union Park, Chapel Pines, New River, Avalon Park and nearby streets. Coverage depends on the provider."),
        ("Will an outside repair void my AC warranty?", "It can cause a dispute if the maker or builder wanted the first look. Call them before you book unless the situation is urgent, and note the time and name."),
        ("Why does my new house feel humid?", "New materials release moisture, and a system set to run in short bursts won't remove much. Check the fan setting first, then ask for an airflow and runtime check."),
        ("Is my Chapel Pines AC due for replacement?", "If it's the original, it is past the usual point for comparing prices. A system that still cools well and needs only small parts can keep going.")],
    "nearby": [A, "zephyrhills", "dade-city"],
    "sources": [("Crystal Lagoons: Epperson project", "https://www.crystal-lagoons.com/proyectos/epperson/"), ("Horizon Palm Realty: Watergrass build years", "https://horizonpalmrealty.com/community/watergrass-wesley-chapel-fl"), ("Homes by Marco: Chapel Pines build years", "https://florida.homesbymarco.com/schools/wesley-chapel-high-school-in-wesley-chapel-florida/subdivisions"), ("U.S. EPA: humidity and mold", U["epamold"]), S_PASCO],
    "place": [{"@type": "Place", "name": n + ", Wesley Chapel", "containedInPlace": PASCO_N} for n in ("Epperson", "Watergrass", "Chapel Pines", "Union Park")],
    "mentions": [WC_W, PASCO_W],
}

ZEPH = {
    "slug": "zephyrhills", "short": "Zephyrhills",
    "title": "AC Repair Zephyrhills, FL | Wesley Chapel Cooling Pros",
    "desc": "AC repair in Zephyrhills, FL for houses, manufactured homes and seasonal residents: package units, ducts and city permits.",
    "h1": "AC Repair in Zephyrhills, FL",
    "card": "Manufactured homes, package units and winter residents.",
    "lead": "Zephyrhills has a large share of manufactured homes and winter residents, and both change how AC repair works. One call connects you with an independent local provider.",
    "chips": ["33540, 33541 & 33542", "Manufactured & site-built homes", "Package units", "Independent local providers"],
    "quick": "AC repair in Zephyrhills covers site-built houses near downtown and a large number of manufactured homes with package units and ducts under the floor. Seasonal owners also need the system to control humidity while they're away. Inside city limits, permits for new equipment go through the city, not the county.",
    "why_h": "Why Zephyrhills AC repair isn't the same as Wesley Chapel's",
    "why_intro": f"<p>The city counted {ext('https://en.wikipedia.org/wiki/Zephyrhills,_Florida', '17,194 people in 2020')}, but the built-up area around it is far bigger. Gall Boulevard (US 301) ties together downtown, Zephyr Park and dozens of communities outside the city line.</p>",
    "why": [
        ("Manufactured homes are the majority in some areas", f'One housing profile puts {ext(ZQ, "mobile homes at about half of all housing in Greater Zephyrhills")}. In Zephyrhills West, the figure is {ext('https://www.point2homes.com/US/Neighborhood/FL/Zephyrhills-West-Demographics.html', 'more than three in four')}. Many use a package unit, a single outdoor cabinet that holds everything. Cooled air travels through ducts below the floor, where damage is easy to miss.'),
        ("Winter residents, empty summers", "Many 55+ communities are busiest from November to April. A home that sits closed in August still takes on moisture every day. The AC has to manage that with nobody there to notice a fault."),
        ("Older streets near downtown", "Small block homes near Fifth Avenue may have had central air added long after they were built. Ducts can be undersized or run through tight spaces, so equipment swaps need a careful look at airflow.")],
    "problems": [
        ("Weak air at the far end", "Double-wides", "Check the crossover duct between the two halves"),
        ("Cool, damp floor or sagging underbelly", "Manufactured homes", "Find the duct leak, then repair the belly liner"),
        ("Package unit hums or won't start", "Units on ground pads", V("ac-capacitor-replacement", "Capacitor and contactor tests")),
        ("Musty smell on return in fall", "Seasonal homes", "Drain, coil and humidity check"),
        ("No heat on the first cold morning", "All-electric homes", V("heat-pump-repair", "Heat pump and heat strip testing"))],
    "tips_h": "Leaving for the summer? Set the AC up first",
    "tips": ["Have the drain flushed and the safety switch tested before you go", "Put in a new filter", "Set the system to run enough to remove moisture; don't switch it off", "Use a thermostat or sensor that sends humidity alerts to your phone", "Ask a neighbor to look at the drain and the pan once a month", "Leave inside doors open so air can move"],
    "topic_h": "Package units and belly ducts explained",
    "topic": f"""<p>A split system has an indoor half and an outdoor half. A package unit puts both in one cabinet beside the home and connects through two large ducts. That makes repairs easier to reach, but the connections sit outside in sun and rain. Look for torn insulation, gaps and animal damage where the ducts enter the skirting.</p>
<p>Under the floor, air moves through a central trunk. A federal energy article on homes in hot, humid climates found {ext(MH, "duct leaks to be a main cause of moisture problems in manufactured homes")}. Cooled air escapes below, and humid air is drawn in to replace it. If your floors feel damp or soft, ask for a duct test before you buy a bigger AC.</p>
<p>Inside the city, the {ext(ZN, "Zephyrhills Building Department")} handles the permit for a new unit. Tell the provider your home is manufactured when you call. Replacement units and duct parts are different, and not every company stocks them. University of Florida guidance for seasonal owners adds that {ext(IF, "running the AC periodically removes moisture while you're away")}.</p>""",
    "cta": ("Need AC repair in Zephyrhills?", "Call and say whether the home is site-built or manufactured. Your call is connected with a local provider."),
    "faqs": [
        ("Which Zephyrhills ZIP codes are covered?", "33540, 33541 and 33542, inside and outside the city limits, including Crystal Springs, subject to the provider's service area."),
        ("Do I need a permit to replace an AC in Zephyrhills?", "Yes. The city's building department issues permits for AC change-outs inside city limits. Outside them, the contractor applies to Pasco County."),
        ("Can a mobile home use a regular AC unit?", "It needs equipment approved for manufactured homes and matched to its ducts. A provider who works on them often will know what fits."),
        ("What should I set my thermostat to when I leave for summer?", "There's no single number that suits every home. The aim is to keep humidity under control. Ask your provider to set up a schedule or a humidity setting and test it before you go."),
        ("Is it worth repairing an older package unit?", "Small electrical parts, yes. A failed compressor or coil on an old unit is a good moment to compare replacement prices.")],
    "nearby": [C, "dade-city", A],
    "sources": [("Point2Homes: Greater Zephyrhills housing profile", ZQ), ("The Laker/Lutz News: permits and growth in Zephyrhills", ZN), ("U.S. Department of Energy archive: moisture problems in manufactured housing (PDF)", MH), ("University of Florida IFAS: closing your seasonal home", IF), S_PASCO, S_DBPR],
    "place": {"@type": "City", "name": "Zephyrhills", "sameAs": "https://en.wikipedia.org/wiki/Zephyrhills,_Florida", "containedInPlace": PASCO_N},
    "mentions": [("Zephyrhills, Florida", "https://en.wikipedia.org/wiki/Zephyrhills,_Florida"), PASCO_W, ("Manufactured housing", "https://en.wikipedia.org/wiki/Manufactured_housing")],
}

LUTZ = {
    "slug": "lutz", "short": "Lutz",
    "title": "AC Repair Lutz, FL | Wesley Chapel Cooling Pros",
    "desc": "AC repair in Lutz, FL: lakefront homes, Cheval and Heritage Harbor, and which county's permit rules apply to your address.",
    "h1": "AC Repair in Lutz, FL",
    "card": "Lake homes and golf communities split between two counties.",
    "lead": "A Lutz address can be in Hillsborough County or Pasco County, and that decides who inspects your new AC. One call connects you with an independent local provider on either side.",
    "chips": ["33548, 33549, 33558 & 33559", "Hillsborough & Pasco", "Lake & golf homes", "Independent local providers"],
    "quick": "AC repair in Lutz ranges from lakeside homes with decades of additions to planned golf communities such as Cheval and Heritage Harbor. The county line runs through the area, so permits, inspections and even the power company can differ between neighbors. Repairs are simple on both sides; replacements need the right county's permit.",
    "why_h": "What to know about AC systems in Lutz",
    "why_intro": f"<p>The census place of Lutz had {ext('https://en.wikipedia.org/wiki/Lutz,_Florida', '23,707 residents in 2020')}, spread along US 41 from the old train depot north toward State Road 54. It never became a city, so there's no Lutz building department.</p>",
    "why": [
        ("Lake lots and damp air", "Dozens of small lakes sit among the oaks. Homes near the water deal with heavy morning humidity, and shaded walls dry slowly. Outdoor units close to the shore or irrigation spray corrode sooner at the base and the electrical panel."),
        ("Homes that grew over time", "In old Lutz, many houses gained a wing, a studio or an enclosed porch. The main AC was often left as it was. A system that seems weak may be healthy but serving far more space than it was meant to."),
        ("Cheval, Heritage Harbor and newer estates", "Large plans in these golf communities often have two or three systems, high ceilings and long runs of duct. Finding the right unit, breaker and thermostat is half the diagnosis.")],
    "problems": [
        ("Rust on the cabinet or coil base", "Lakefront and irrigated yards", "Move the spray, treat the base, check the wiring"),
        ("Sticky rooms with a cool thermostat", "Shaded lake homes", "Runtime, fan and dehumidifier options"),
        ("Added studio stays hot", "Older homes off US 41", V("ac-installation", "A separate ductless unit")),
        ("Refrigerant low every spring", "Systems past 10 years", V("ac-refrigerant-leak", "A leak search, not another top-off")),
        ("One of three systems is down", "Cheval, Heritage Harbor", V("emergency-ac-repair", "Decide how urgent it is"))],
    "tips_h": "How to find out which county you're in",
    "tips": ["Look at your property tax bill; it names the county", "Don't go by the ZIP code, because 33549 and 33559 cross the line", "Check your trash or water bill if you rent", "Tell the contractor before they quote, so the right permit fee is included", "Ask to see the permit number once it's issued"],
    "topic_h": "Hillsborough or Pasco: how the permit rules compare",
    "topic": f"""<div class="tablewrap"><table><thead><tr><th scope="col">Question</th><th scope="col">Hillsborough side</th><th scope="col">Pasco side</th></tr></thead><tbody>
<tr><td>Replace a small part</td><td>{ext(HC, "No permit if it doesn't change the equipment's approval or safety")}</td><td>{ext(U["permits"], "Repair of existing AC is exempt")}</td></tr>
<tr><td>Replace the equipment</td><td>Permit needed</td><td>Permit needed</td></tr>
<tr><td>Emergency replacement</td><td>Application can follow by the next working business day</td><td>Ask the county before work starts</td></tr>
<tr><td>Who to ask</td><td>Hillsborough County Development Services</td><td>Pasco County Building Construction Services</td></tr></tbody></table></div>
<p>The Hillsborough emergency rule is useful in a heat wave: a contractor can restore cooling and file right after. It isn't a way around the permit. The {ext(U["dbpr"], "state DBPR license search")} works the same on both sides of the line.</p>
<p>Rebates may differ as well. {ext(U["teco"], "Tampa Electric's program")} applies only to its own customers, so read the name on your power bill.</p>""",
    "cta": ("AC problem in Lutz?", "Call with your street and county, and be connected with a provider who covers it."),
    "faqs": [
        ("Do you cover both the Hillsborough and Pasco sides of Lutz?", "Yes. Requests are accepted for 33548, 33549, 33558 and 33559. The provider confirms whether they work on your side of the line."),
        ("How much humidity is too much in a lake home?", "Aim to stay below 60 percent indoors. If the AC cools well but the meter reads higher, ask about runtime, fan settings and a dehumidifier."),
        ("Can lake water or irrigation damage my AC?", "Constant spray can. It leaves minerals on the coil and speeds up rust. Turn sprinkler heads away and rinse the coil gently with the power off."),
        ("Do Cheval and Heritage Harbor need HOA approval for a new AC?", "Often for a change in location, noise or screening. Check with the association before you sign a contract.")],
    "nearby": [B, "land-o-lakes", A],
    "sources": [("Hillsborough County: work exempt from permits", HC), S_PASCO, ("Tampa Electric: energy efficiency programs (PDF)", U["teco"]), ("Wikipedia: Lutz, Florida (2020 census figures)", "https://en.wikipedia.org/wiki/Lutz,_Florida"), S_DBPR],
    "place": {"@type": "Place", "name": "Lutz, Florida", "sameAs": "https://en.wikipedia.org/wiki/Lutz,_Florida", "containedInPlace": [HILLS_N, PASCO_N]},
    "mentions": [("Lutz, Florida", "https://en.wikipedia.org/wiki/Lutz,_Florida"), ("Hillsborough County, Florida", "https://en.wikipedia.org/wiki/Hillsborough_County,_Florida"), PASCO_W],
}

LOL = {
    "slug": "land-o-lakes", "short": "Land O' Lakes",
    "title": "AC Repair Land O' Lakes, FL | Wesley Chapel Cooling Pros",
    "desc": "AC repair in Land O' Lakes, FL: Lake Padgett, Connerton, Bexley and Wilderness Lake homes, storm surges, humidity and permit basics.",
    "h1": "AC Repair in Land O' Lakes, FL",
    "card": "Older lake estates beside large new communities.",
    "lead": "From horse lots at Lake Padgett to new streets in Bexley, Land O' Lakes homes put very different demands on an AC. One call connects you with an independent local provider.",
    "chips": ["34637, 34638 & 34639", "Lake & planned communities", "Pasco County", "Independent local providers"],
    "quick": "AC repair in Land O' Lakes deals with two main groups: older homes on lakes and acreage, and planned communities from the 2000s onward such as Connerton and Bexley. Surge damage, aging ducts and damp lake air lead the list in the first group. Drain clogs and setup faults are more common in the second.",
    "why_h": "Local conditions that wear on AC systems",
    "why_intro": f"<p>Land O' Lakes grew from 31,996 people in 2010 to {ext(LL, '35,929 in the 2020 Census')}, and that leaves out Connerton, which is counted by itself. US 41 (Land O' Lakes Boulevard) runs through the middle, with State Road 54 to the south and the Conner Preserve to the north.</p>",
    "why": [
        ("Lake Padgett and the older estates", f'A local guide describes {ext("https://www.homes.com/land-o-lakes-fl/neighborhood/land-o-lakes", "Lake Padgett Estates as older homes where owners can keep horses")}. Long wire runs, detached garages and barns are part of the picture. Dust and hay clog outdoor coils faster than lawn clippings do.'),
        ("The 2000s building boom", "Communities such as Wilderness Lake Preserve, Oakstead and early Connerton filled up in that decade. Their first systems have mostly reached the age when a big repair needs a second thought."),
        ("Bexley and newer Connerton", "Recent homes are tighter and better insulated, which is good for bills. It also means indoor moisture has fewer ways out, so correct sizing and airflow matter more.")],
    "problems": [
        ("Dead after a thunderstorm", "Homes on long overhead or rural lines", "Check the breaker, wait five minutes, then have the board and contactor tested"),
        ("Coil caked with dust or hay", "Acreage and horse lots", V("ac-maintenance", "Cleaning twice a year")),
        ("Garage unit leaks each summer", "2000s communities", V("ac-leaking-water", "A lasting drain repair")),
        ("Humming condenser", "Sunny, open lots", V("ac-capacitor-replacement", "Capacitor check")),
        ("Heating bill jumps in January", "All-electric homes", V("heat-pump-repair", "Look for stuck heat strips"))],
    "tips_h": "Protecting an AC from storms",
    "tips": ["Ask an electrician about a whole-house surge protector and one at the outdoor unit", "Turn cooling off during a severe lightning storm if you're home", "After an outage, wait at least five minutes before you restart", "Clear branches and palm fronds from the unit before switching it on", "If the unit was under water, leave the breaker off until it has been inspected", "Photograph damage before anything is moved"],
    "topic_h": "Did the storm kill it, or did it just trip?",
    "topic": f"""<p>Many storm calls end with a simple reset. Work through this first:</p>
<ol class="steps"><li>Look at the thermostat. A blank screen may only need batteries or a reset breaker.</li><li>Check both breakers, indoor and outdoor. Reset each one time.</li><li>Look for a full drain pan. A long run before the storm may have tripped the float switch.</li><li>Wait, then try again. Many systems have a built-in delay.</li></ol>
<p>If the indoor fan runs and the outdoor unit stays silent, a contactor, capacitor or control board may have been hit. That needs a meter. Tell the provider there was a storm and roughly when, because insurers may ask for a written cause.</p>
<p>Homes in flood zones face extra rules after major damage, and {ext("https://lakerlutznews.com/pasco-must-follow-flood-zone-rules-when-rebuilding/", "Pasco County decides whether a home counts as substantially damaged")}. Be wary of door-knockers, and check every contractor on the {ext(U["dbpr"], "DBPR database")}.</p>""",
    "cta": ("AC out after a storm in Land O' Lakes?", "Call to be connected with a local provider who can test it."),
    "faqs": [
        ("What Land O' Lakes areas are covered?", "ZIP codes 34637, 34638 and 34639, including Connerton, Bexley, Wilderness Lake Preserve, Oakstead, Lake Padgett Estates and The Groves."),
        ("Does insurance cover an AC hit by lightning?", "Some policies cover lightning or surge damage, and others limit it. Report it soon, keep the failed part if you can and ask for a written cause."),
        ("How do I keep horses' dust and hay out of my AC?", "Place hay and feed well away from the outdoor unit, rinse the coil more often and check indoor filters every few weeks."),
        ("Who issues AC permits in Land O' Lakes?", "Pasco County does, because the community is unincorporated. The contractor normally applies for a change-out.")],
    "nearby": ["lutz", B, A],
    "sources": [("U.S. Census Bureau: QuickFacts, Land O' Lakes CDP", LL), ("Homes.com: Land O' Lakes neighborhood guide", "https://www.homes.com/land-o-lakes-fl/neighborhood/land-o-lakes"), ("The Laker/Lutz News: Pasco flood zone rebuilding rules", "https://lakerlutznews.com/pasco-must-follow-flood-zone-rules-when-rebuilding/"), S_PASCO, S_DBPR],
    "place": {"@type": "Place", "name": "Land O' Lakes, Florida", "sameAs": "https://en.wikipedia.org/wiki/Land_O%27_Lakes,_Florida", "containedInPlace": PASCO_N},
    "mentions": [("Land O' Lakes, Florida", "https://en.wikipedia.org/wiki/Land_O%27_Lakes,_Florida"), PASCO_W],
}

DADE = {
    "slug": "dade-city", "short": "Dade City",
    "title": "AC Repair Dade City, FL | Wesley Chapel Cooling Pros",
    "desc": "AC repair in Dade City, FL, plus San Antonio and St. Leo: older homes, mini-splits, rural properties and city permit steps.",
    "h1": "AC Repair in Dade City, FL",
    "card": "Historic homes, mini-splits and rural properties.",
    "lead": "Homes built before central air need a different approach. One call connects you with an independent local AC provider for Dade City, San Antonio, St. Leo and the farms between them.",
    "chips": ["33523, 33525, 33574 & 33576", "Older homes & mini-splits", "City & rural", "Independent local providers"],
    "quick": "AC repair in Dade City often means older houses with added ducts, ductless mini-splits and rural homes at the end of long power lines. Inside the city, and in San Antonio and St. Leo, building permits run through the Dade City Building Department.",
    "why_h": "Why older Dade City homes are harder to cool",
    "why_intro": f"<p>Dade City is the county seat, with {ext('https://census.gov/quickfacts/fact/table/dadecitycityflorida/PST120223', '7,275 residents in the 2020 Census')} and fast growth since. The {ext('https://en.wikipedia.org/wiki/Pasco_County_Courthouse', '1909 courthouse')} still marks the center of a downtown full of buildings that predate air conditioning.</p>",
    "why": [
        ("Houses designed for breezes", "Porches, tall windows and raised floors kept these homes bearable before AC. They also leak air. Cooling one well starts with sealing gaps, because a bigger unit just pulls in more damp air."),
        ("Ducts where there was no room", "When central air came later, ducts were squeezed into low attics or crawl spaces. Sharp bends and thin insulation are common, and rodents find them easily."),
        ("Hills, groves and long driveways", "Rural homes toward Trilby, Lacoochee and Blanton may see voltage dips when big equipment starts. Low voltage makes motors run hot. If your lights dim whenever the AC starts, mention it.")],
    "problems": [
        ("Mini-split drips indoors", "Bungalows and additions", V("ac-leaking-water", "Clear the hose and clean the wheel")),
        ("Mini-split shows an error code", "Any ductless unit", "Write the code down, then look up the model number"),
        ("Strong AC, humid rooms", "Raised wood-floor homes", "Seal the floor and ducts before resizing"),
        ("Lights dim at start-up", "Rural properties", V("ac-capacitor-replacement", "Voltage and capacitor tests")),
        ("One floor stays hot", "Two-story farmhouses", V("ac-installation", "Add a ductless zone upstairs"))],
    "tips_h": "Looking after a ductless mini-split",
    "tips": ["Wash the plastic filters every two to four weeks in the cooling season", "Look up into the outlet with a flashlight; black specks on the wheel mean it needs a deep clean", "Check that the drain hose outside isn't kinked, buried or full of ants", "Don't block the indoor head with curtains or tall furniture", "Use the same mode on every head if they share one outdoor unit", "Keep the model numbers of both halves with your papers"],
    "topic_h": "Who handles AC permits in Dade City, San Antonio and St. Leo?",
    "topic": f"""<p>This part of the county doesn't follow the usual rule. The {ext(DP, "Dade City Building Department")} handles permits in the city. For AC work, its checklist asks for the number of units, the tonnage, whether it's an equal change-out and the AHRI details that prove the parts match.</p>
<p>San Antonio residents start with their own city hall, then {ext(SA, "take the approved application to Dade City for the building permit")}. St. Leo works in a similar way. Homes outside all three go to Pasco County.</p>
<p>Contractors must be registered with the city before a permit is released, so ask about it early. In a historic home, also check whether changes to the outside, such as a wall-mounted condenser or line cover, need review.</p>
<p>Repairing a part on the system you own is a much smaller matter. If replacement is on the table, the {V("ac-replacement", "replacement guide")} explains what a good quote should show.</p>""",
    "cta": ("AC or mini-split trouble in Dade City?", "Call to be connected with a provider who covers east Pasco County."),
    "faqs": [
        ("What areas around Dade City are covered?", "ZIP codes 33523, 33525, 33574 and 33576, including San Antonio, St. Leo, Lake Jovita, Trilby and Lacoochee. Rural coverage varies by provider."),
        ("Can any AC company repair a mini-split?", "Not all of them do. Ask whether they work on your brand and whether they can get its circuit boards."),
        ("Is it better to add ducts or a mini-split in an old house?", "Mini-splits often suit homes with no space for ducts, since they need only a small wall opening. Ducts can still work if there's a proper route and the house is sealed."),
        ("Can I put central air in a historic Dade City home?", "Usually, but plan the route and any outside changes first. Ask the building department what it needs before you accept a quote.")],
    "nearby": ["zephyrhills", C, "land-o-lakes"],
    "sources": [("City of Dade City: building permit requirements", DP), ("City of San Antonio, FL: building permits", SA), ("U.S. Census Bureau: QuickFacts, Dade City", "https://census.gov/quickfacts/fact/table/dadecitycityflorida/PST120223"), S_PASCO, S_DBPR],
    "place": {"@type": "City", "name": "Dade City", "sameAs": "https://en.wikipedia.org/wiki/Dade_City,_Florida", "containedInPlace": PASCO_N},
    "mentions": [("Dade City, Florida", "https://en.wikipedia.org/wiki/Dade_City,_Florida"), PASCO_W, ("Pasco County Courthouse", "https://en.wikipedia.org/wiki/Pasco_County_Courthouse")],
}

PAGES = [P33543, P33544, P33545, ZEPH, LUTZ, LOL, DADE]
