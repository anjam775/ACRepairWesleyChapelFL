"""Service page content. One keyword cluster per page (see PLAN.md)."""
from common import U, ext, PHONE_DISPLAY

WC = ("Wesley Chapel, Florida", "https://en.wikipedia.org/wiki/Wesley_Chapel,_Florida")
S_PERMIT = ("Pasco County Building Construction Services", U["permits"])
S_FORMS = ("Pasco County: permits, forms and 2026 building code notice", U["forms"])
S_DBPR = ("Florida DBPR: license search", U["dbpr"])
S_CILB = ("Florida DBPR: construction industry license classes", U["cilb"])
S_DOE = ("U.S. Department of Energy: Energy Saver 101, home cooling (PDF)", U["doe101"])
S_GUIDE = ("U.S. Department of Energy: Energy Saver guide (PDF)", U["doeguide"])
S_STAR = ("ENERGY STAR: heating and cooling maintenance checklist", U["estar"])
S_608 = ("U.S. EPA: Section 608 refrigerant rules", U["epa608"])
S_NAHB = ("National Association of Home Builders: new refrigerants and the EPA rule", U["nahb"])
S_553 = ("Florida Statutes § 553.912: air conditioners", U["s553"])
S_SEER = ("City of Coral Springs, FL: SEER2 minimum efficiency standards", U["seer2"])

EMERGENCY = {
    "slug": "emergency-ac-repair",
    "related": ["ac-not-cooling", "ac-leaking-water", "ac-capacitor-replacement"],
    "title": "Emergency AC Repair in Wesley Chapel, FL | Cooling Pros",
    "desc": f"Emergency AC repair in Wesley Chapel, FL: what to shut off, how to stay safe in the heat and who to call. Call {PHONE_DISPLAY}.",
    "h1": "Emergency AC Repair in Wesley Chapel, FL",
    "lead": "When the AC quits on a hot afternoon, the first job is keeping people safe. The second is protecting the system and the house. One call connects you with an independent local provider.",
    "chips": ["No cooling", "Water leaks", "Tripped breakers", "Independent local providers"],
    "safety": '<p class="localnote"><strong>If someone is confused, faints or has hot skin:</strong> these can be signs of heat stroke. Call 911 first and move them somewhere cool. If you smell burning or see smoke at the unit, turn off the breaker if it is safe, leave the house and call 911.</p>',
    "quick": "Emergency AC repair in Wesley Chapel is for a cooling failure that puts people or the house at risk: no cooling in dangerous heat, water coming through a ceiling, or a burning smell. Turn the system off, protect anyone sensitive to heat, then call. Provider availability varies, so ask about timing when you are connected.",
    "table_h": "Is it an AC emergency?",
    "table": {"head": ["What is happening", "How urgent it is", "What to do now"], "rows": [
        ["Burning smell, smoke or sparks", "Fire risk", "Breaker off if safe, get out, call 911"],
        ["No cooling, with a baby, an older adult or a sick person at home", "Urgent in hot weather", "Move them somewhere cool, then call"],
        ["Water dripping through a ceiling", "Urgent: damage is spreading", "System off, catch the water, call"],
        ["Breaker trips again after one reset", "Urgent: electrical fault", "Leave it off and call"],
        ["Ice on the coil or copper line", "Same day if you can", '<a href="/services/frozen-ac-coil/">Thaw it safely</a>'],
        ["Weak cooling, but the house stays livable", "Can wait for normal hours", 'Book a regular <a href="/">AC repair</a> visit'],
        ["One room is warmer than the rest", "Not an emergency", "Check vents and the filter, then book a visit"]]},
    "cta1": ("No cooling and the house is heating up?", "Call to be connected with a local AC provider and ask about timing."),
    "included_h": "What an urgent AC visit usually covers",
    "included": ["Making the system safe and checking for burnt wiring", "Testing the breaker, disconnect, contactor and capacitor", "Checking the thermostat and low-voltage circuit", "Clearing a blocked condensate drain and testing the float switch", "Measuring airflow, refrigerant pressures and temperatures", "Restoring cooling if the part is on the truck, or explaining what must be ordered", "A written note of the fault, the repair and anything still at risk"],
    "process_h": "What to do while you wait",
    "process": [
        ("Turn cooling off", "Set the thermostat to Off. If the system is iced over, leave the fan on so the ice melts."),
        ("Check three quick things", "Look at the breaker, the filter and the drain pan. Reset a tripped breaker once only."),
        ("Contain any water", "Put a bucket or towels under the leak and move furniture. Take photos for your insurer."),
        ("Slow the heat", "Close blinds on the sunny side, skip the oven and dryer, and use fans in rooms with people in them."),
        ("Move people who are at risk", "Go to a neighbor's home, a library or a shop with cooling. Don't wait for the repair."),
        ("Write down the details", "Note the brand, the age, the sounds or smells and when it began. It helps the provider bring the right parts.")],
    "sections": [
        ("Who is most at risk when the AC fails",
         f"""<p>The CDC says {ext(U["cdc65"], "people aged 65 or older are more prone to heat-related health problems")}. They adjust to heat less well, and some medicines make it harder still. Ready.gov adds {ext(U["ready"], "children and people with chronic conditions")} to the list, and notes that humidity makes heat feel worse.</p>
<p>Don't rely on the thermostat number alone. A closed house with no airflow can become unsafe before it feels extreme. Pets need water and a cool floor too.</p>"""),
        ("What usually causes a sudden AC failure",
         """<h3>Electrical parts</h3><p><a href="/services/ac-capacitor-replacement/">Capacitors</a> and contactors fail most often during long, hot runs. The outdoor unit may hum, click or stay silent. These parts are small and common, so many providers carry them.</p>
<h3>A drain safety switch doing its job</h3><p>If the drain line clogs, a float switch can shut the whole system down. It looks like a dead AC, but the switch has stopped an overflow. Clearing the line and the pan often restores cooling. See <a href="/services/ac-leaking-water/">AC water leak repair</a>.</p>
<h3>Storm and surge damage</h3><p>A lightning strike nearby or a rough power return can burn a control board or contactor. If the power has just come back, wait about five minutes before you switch cooling on. That lets pressures settle and protects the compressor.</p>
<h3>Compressor failure</h3><p>A hard-starting compressor may trip the breaker every time. Repeated resets can turn a repair into a replacement.</p>"""),
        ("If the system can't be fixed on the first visit",
         """<p>Some parts, such as coils, control boards and brand-specific motors, have to be ordered. Ask these questions before the provider leaves:</p>
<ul><li>Is it safe to run the system at all until the part arrives?</li><li>Which part is needed, and when is it expected?</li><li>Is there a loan or rental portable unit, or should you buy one for a bedroom?</li><li>Is the part under the maker's warranty?</li></ul>
<p>You don't have to choose a whole new system that same evening. If replacement comes up, ask for the diagnosis in writing and compare options on the <a href="/services/ac-replacement/">AC replacement page</a>.</p>"""),
        ("How to avoid the next breakdown",
         f"""<p>ENERGY STAR's {ext(U["estar"], "maintenance checklist")} covers the parts behind many summer failures: electrical connections, the condensate drain, both coils and the refrigerant level. An <a href="/services/ac-maintenance/">AC tune-up in early spring</a> finds a weak capacitor before the first long hot spell. Between visits, change the filter and look at the drain pan once a month in summer.</p>""")],
    "cta2": ("Breaker tripped a second time?", "Leave it off. Call to reach a local provider who can find the fault."),
    "cost_h": "What affects the cost of an urgent repair",
    "cost": [("Timing", "evening, weekend and holiday visits may carry an extra charge."), ("Diagnostic fee", "ask whether it is credited toward the repair."), ("The failed part", "a capacitor is minor; a compressor is major."), ("Water damage", "drying and ceiling repairs are separate from the AC work."), ("Warranty", "covered parts can still leave you with labor to pay.")],
    "cost_note": "Ask for the visit charge before anyone drives out, and the full repair price in writing before work starts.",
    "diy_h": "What you can safely check",
    "diy_ok": ["Thermostat mode, setpoint and batteries", "The air filter", "A tripped breaker, reset one time", "A full drain pan or visible water", "Leaves or bags blocking the outdoor unit"],
    "diy_pro": ["The breaker trips again", "You smell burning or hear buzzing", "The outdoor fan doesn't spin", "Ice returns after a full thaw", "Water keeps coming back"],
    "legal_h": "Permits, licensing and insurance",
    "legal": f"""<p>Pasco County lists {ext(U["permits"], "repair of existing AC equipment as exempt from a permit")}. If the repair becomes a system change, the mechanical work needs one, even in a rush. Ask the contractor for a Florida license number and check it on the {ext(U["dbpr"], "DBPR license search")}. It takes about a minute on a phone.</p>
<p>Homeowners insurance often treats a worn-out AC as maintenance. Sudden water damage may be handled differently, so keep photos and the provider's written findings, then ask your insurer.</p>""",
    "local": 'In two-story homes in Seven Oaks and Meadow Pointe, a clogged drain upstairs can show up as a stain on the ceiling below. Around Quail Hollow and the older parts of 33544, large lots and trees mean outdoor units collect leaves and need clear space. Storm outages on the longer lines around Land O\' Lakes can take out a control board. If your system also provides heat, tell the provider it may be a heat pump and read <a href="/services/heat-pump-repair/">heat pump repair in Wesley Chapel</a>.',
    "cta3": ("Need urgent AC help in Wesley Chapel?", "Call and describe what is happening. Your call is connected with an independent local provider."),
    "faqs": [
        ("What counts as an AC emergency?", "A burning smell, smoke, water coming through a ceiling, or no cooling in dangerous heat with a vulnerable person at home. Weak cooling in a livable house can usually wait for a normal visit."),
        ("Can a provider come tonight?", "It depends on which providers are working and how busy they are. This site can't promise a time. Ask about the earliest visit and any extra charge when you are connected."),
        ("Should I keep resetting the breaker?", "No. Reset it once. If it trips again, there is a fault, and more resets can damage the compressor or overheat the wiring."),
        ("How long does a frozen AC take to thaw?", "Often several hours, depending on how much ice there is. Keep cooling off and the fan on, and put towels down for the meltwater."),
        ("Is it safe to sleep in a house with no AC?", "That depends on the heat and the people. For babies, older adults and anyone who is ill, plan to sleep somewhere cool. Watch for confusion, vomiting or fainting, and call 911 if they appear."),
        ("Will a portable AC help until the repair?", "A portable or window unit can keep one bedroom comfortable. Plug it straight into a wall outlet, not a power strip or a light extension cord.")],
    "sources": [("CDC: heat and older adults", U["cdc65"]), ("Ready.gov: extreme heat", U["ready"]), S_STAR, S_PERMIT, S_DBPR],
    "service_type": "Emergency air conditioning repair",
    "about_thing": ("Air conditioning", "https://en.wikipedia.org/wiki/Air_conditioning"),
    "mentions": [WC, ("Heat stroke", "https://en.wikipedia.org/wiki/Heat_stroke")],
}

REPLACEMENT = {
    "slug": "ac-replacement",
    "related": ["ac-installation", "ac-refrigerant-leak", "heat-pump-repair"],
    "title": "AC Replacement in Wesley Chapel, FL | Cooling Pros",
    "desc": f"AC replacement in Wesley Chapel, FL: repair or replace, SEER2, new refrigerants, Pasco County permits and rebates. Call {PHONE_DISPLAY}.",
    "h1": "AC Replacement in Wesley Chapel, FL",
    "lead": "An old system that keeps failing raises a hard question: fix it again, or change it? This page helps you decide, and one call connects you with an independent local provider.",
    "chips": ["Central AC & heat pumps", "Matched systems", "Pasco County permits", "Independent local providers"],
    "quick": "AC replacement in Wesley Chapel means removing the old condenser and air handler and fitting a matched pair sized for your home. It makes sense when the compressor or coil fails on a system more than 10 years old, or when repairs keep adding up. Pasco County requires a permit for mechanical work.",
    "table_h": "Repair or replace: how to read the signs",
    "table": {"head": ["What you have", "Usually points to", "Why"], "rows": [
        ["Under 10 years old, one failed part", "Repair", "The rest of the system has life left"],
        ["Compressor failed, warranty still active", "Repair or replace: price both", "The part may be covered, but labor and refrigerant may not be"],
        ["Compressor failed or <a href=\"/services/ac-refrigerant-leak/\">coil leaking</a>, more than 10 years old", "Replace", "A major part costs a lot on aging equipment"],
        ["Uses R-22 refrigerant", "Replace", "R-22 is no longer made or imported in the U.S."],
        ["Third repair in two summers", "Replace", "Several parts are wearing out together"],
        ["Rooms stay humid or uneven", "Check sizing and ducts first", "A new unit on bad ducts keeps the same problem"]]},
    "cta1": ("Facing a large repair bill?", "Call to reach a local provider who can price the repair and the replacement side by side."),
    "included_h": "What an AC change-out should include",
    "included": ["A load calculation for the house, not a copy of the old tonnage", "A duct inspection, with leaks and undersized returns noted", "A matched outdoor unit and indoor coil or air handler", "Recovery of the old refrigerant", "New or properly flushed refrigerant lines", "A new drain connection, float switch and drain pan where needed", "Tie-downs that suit Florida wind rules", "A start-up test with airflow, charge and temperatures recorded", "The Pasco County permit and final inspection"],
    "process_h": "How AC replacement works, step by step",
    "process": [
        ("Diagnosis first", "The provider confirms what failed and whether a repair is still sensible."),
        ("Measure the home", "Window area, insulation, ceiling height, orientation and ducts all change the size you need."),
        ("Compare written quotes", "Each one should list model numbers, SEER2, tonnage, duct work, permit and warranty."),
        ("Pull the permit", "The contractor applies to Pasco County before work begins."),
        ("Remove and install", "Refrigerant is recovered, the old equipment goes, and the new pair is set, piped, wired and drained."),
        ("Test and inspect", "The system is charged and tested, then the county inspection closes the permit."),
        ("Register the warranty", "Many makers shorten the parts warranty if you miss the registration window.")],
    "sections": [
        ("SEER2 ratings: what the number means here",
         f"""<p>SEER2 measures how much cooling you get per unit of electricity over a season. In the Southeast, which includes Florida, {ext(U["seer2"], "smaller split air conditioners must reach at least 14.3 SEER2")}. Units of 45,000 BTU per hour or more have a minimum of 13.8.</p>
<p>A higher number saves more in a place with a long cooling season, but only if the system is sized and installed well. Ask each provider to estimate yearly savings for your home. Compare that with the price gap between models. Two-stage and variable-speed units also run longer at low power, which helps pull out humidity.</p>"""),
        ("Refrigerant has changed: R-410A, R-454B and R-32",
         f"""<p>New home systems now use refrigerants with a lower climate impact, mainly {ext(U["nahb"], "R-32 and R-454B")}. They have a “lower flammability” safety class, so the equipment is designed differently. Old and new types can't be mixed.</p>
<p>The rules moved in 2026. The EPA now lets {ext(U["nahb"], "older R-410A units be installed until the supply runs out")}. That gives you two fair questions for any quote: which refrigerant does this system use, and why do you suggest it? If you own a working R-410A system, you can keep it and repair it.</p>"""),
        ("Why both halves should match",
         """<p>The outdoor unit and indoor coil are tested as a pair. Changing only one can cut efficiency, void a warranty or leave you with two refrigerant types that don't work together. Ask for the AHRI certificate number. It shows that the exact pair was rated as a system.</p>
<p>There are exceptions. If the outdoor unit is a few years old and a matching coil is still made, a partial change can be fair. Get that reasoning in writing.</p>"""),
        ("Size and ducts matter more than brand",
         f"""<p>Bigger isn't better. The Department of Energy says {ext(U["doeguide"], "an oversized air conditioner performs less efficiently and effectively")} than one that fits. It cools fast, shuts off early and leaves the air damp. In Pasco County's humidity, that feels like a cold, sticky house.</p>
<p>Florida law speaks to this too. {ext(U["s553"], "Section 553.912")} states the Legislature's intent that replacement systems be installed with a sizing analysis and a duct inspection. If a quote skips both, ask why.</p>"""),
        ("Rebates depend on your electric company",
         f"""<p>Homes around Wesley Chapel don't all have the same power company. Check your bill before you count on a rebate.</p>
<ul><li><strong>Withlacoochee River Electric Cooperative:</strong> serves much of the area. Ask {ext(U["wrec"], "WREC")} what it offers now.</li>
<li><strong>Tampa Electric:</strong> its program lists {ext(U["teco"], "a small rebate at 15.2 SEER2 and a larger one at 16.2 SEER2")}.</li>
<li><strong>Duke Energy:</strong> lists {ext(U["duke"], "HVAC rebates that require a Home Energy Check first")}.</li></ul>
<p>Amounts and rules change, so confirm them with the utility before you sign.</p>""")],
    "cta2": ("Want a second opinion before you replace?", "Call to be connected with an independent local provider."),
    "cost_h": "What affects AC replacement cost",
    "cost": [("Size", "tonnage should come from a load calculation."), ("Efficiency and stages", "variable-speed systems cost more up front."), ("Type", "a heat pump and a cooling-only system with heat strips are priced differently."), ("Ducts", "sealing, resizing or replacing runs adds labor."), ("Location", "attic air handlers take longer than garage ones."), ("Electrical and drain work", "a new breaker, disconnect, pad or drain may be needed."), ("Permit and warranty", "both should be shown as separate lines.")],
    "cost_note": "Get at least two written quotes with model numbers, so you can compare the same thing. A quote that only says “3-ton system” isn't enough.",
    "diy_h": "What you can do yourself",
    "diy_ok": ["Read the labels for model, age and refrigerant", "Gather past repair bills", "Look up warranty registration", "Check which utility serves you", "Note the rooms that never feel right"],
    "diy_pro": ["Refrigerant has to be recovered", "Wiring or a breaker must change", "The air handler is in the attic", "Ducts need work", "A permit is needed, which applies to change-outs"],
    "legal_h": "Pasco County permits and Florida licensing",
    "legal": f"""<p>Wesley Chapel has no city hall, so permits go through {ext(U["permits"], "Pasco County Building Construction Services")}. The county requires a permit for all mechanical work, whatever the price. Unpermitted work can lead to a lien, and late permits cost double plus a fine.</p>
<p>The code is changing too. Pasco County says permit submissions from {ext(U["forms"], "December 31, 2026 must meet the 9th Edition (2026) Florida Building Code")}. Ask your contractor which edition the job falls under.</p>
<p>Check that the contractor holds {ext(U["cilb"], "a Florida Class A or Class B air conditioning license")} in the {ext(U["dbpr"], "DBPR database")}, and that the name matches the quote.</p>""",
    "local": 'Homes from the early 2000s in Meadow Pointe, Lexington Oaks and Seven Oaks are at the age where a second change-out is common. In newer areas such as Epperson, Watergrass and Wiregrass Ranch, check the builder and maker warranties before you replace anything. In Lutz, check which county you are in first, because the permit office differs. For a brand-new space or a first-time system, see <a href="/services/ac-installation/">AC installation in Wesley Chapel</a>.',
    "cta3": ("Ready to compare replacement options?", "Call to be connected with a local provider for a written quote."),
    "faqs": [
        ("How long does an AC last in Florida?", "The Department of Energy suggests looking at replacement once a system is more than 10 years old. Florida systems run for much of the year, so care and installation quality make a big difference."),
        ("Do I need a permit to replace my AC in Wesley Chapel?", "Yes, plan on one. Pasco County requires a permit for all mechanical work. It only exempts repairs to existing equipment. The contractor normally applies."),
        ("Can I replace only the outdoor unit?", "Sometimes, but the two halves must be a rated match and use the same refrigerant. On an older system, replacing both is usually the sounder choice."),
        ("Can I still buy an R-410A system?", "The EPA now allows existing R-410A units to be installed until supplies run out. New models use R-32 or R-454B. Ask about long-term parts and refrigerant before you choose either."),
        ("How long does AC replacement take?", "A simple change-out often takes about a day. Duct changes, electrical work or a new air handler location can add time."),
        ("Should I replace the ducts at the same time?", "Only if an inspection shows a need. Leaking, crushed or undersized ducts can waste the gains from a new system, so test them before you decide.")],
    "sources": [S_PERMIT, S_FORMS, S_553, S_SEER, S_NAHB, S_GUIDE, ("Tampa Electric: energy efficiency programs (PDF)", U["teco"]), ("Duke Energy: home improvement rebates", U["duke"]), S_CILB, S_DBPR],
    "service_type": "Air conditioning replacement",
    "about_thing": ("Air conditioning", "https://en.wikipedia.org/wiki/Air_conditioning"),
    "mentions": [WC, ("Seasonal energy efficiency ratio", "https://en.wikipedia.org/wiki/Seasonal_energy_efficiency_ratio"), ("R-410A", "https://en.wikipedia.org/wiki/R-410A")],
}

INSTALLATION = {
    "slug": "ac-installation",
    "related": ["ac-replacement", "heat-pump-repair", "ac-maintenance"],
    "title": "AC Installation in Wesley Chapel, FL | Cooling Pros",
    "desc": f"AC installation in Wesley Chapel, FL for additions, garages, lanais and new homes: system types, sizing, ducts and permits. Call {PHONE_DISPLAY}.",
    "h1": "AC Installation in Wesley Chapel, FL",
    "lead": "Adding cooling where there was none takes more planning than swapping old for new. One call connects you with an independent local provider for additions, garages, bonus rooms and whole homes.",
    "chips": ["Central AC", "Ductless mini-splits", "Additions & garages", "Independent local providers"],
    "quick": "AC installation in Wesley Chapel covers new cooling for a space that has none: an addition, a garage, a finished lanai, a detached building or a new home. The main choices are extending your central system, adding a ductless mini-split or fitting a second system. Mechanical and electrical work need Pasco County permits.",
    "table_h": "Which type of AC fits your space?",
    "table": {"head": ["Space", "Often a good fit", "Watch for"], "rows": [
        ["Room addition", "Mini-split, or a new duct run if the main system has spare capacity", "Overloading the existing system"],
        ["Garage or workshop", "Ductless mini-split", "Insulation, and never sharing air with the house"],
        ["Enclosed lanai or sunroom", "Ductless mini-split", "Large glass areas and strong afternoon sun"],
        ["Bonus room over the garage", "Mini-split or a zoned duct run", "Heat from the garage and attic"],
        ["Detached office or in-law suite", "Its own mini-split or small split system", "Separate electrical circuit"],
        ["New home or full renovation", "Central split system or heat pump with new ducts", "Duct design before the drywall goes up"]]},
    "cta1": ("Planning an addition or a garage conversion?", "Call to reach a local provider who can match the system to the space."),
    "included_h": "What a new AC installation includes",
    "included": ["A room-by-room heating and cooling load calculation", "Equipment selection with model numbers and SEER2 ratings", "Duct design, or line-set routing for a ductless system", "A level pad or wall bracket with storm tie-downs", "A dedicated circuit and outdoor disconnect", "Refrigerant piping, a pressure test and a deep vacuum", "A condensate drain with a safety switch", "Thermostat or remote setup and a walk-through", "Permits and inspections"],
    "process_h": "How a new system goes in",
    "process": [
        ("Site visit", "The provider looks at the space, insulation, windows, electrical panel and drain route."),
        ("Load calculation", "The size comes from heat gain, not from floor area alone."),
        ("Design", "You agree on the indoor unit location, the line route and where the outdoor unit will sit."),
        ("Permits", "Mechanical and electrical permits are filed with Pasco County, along with any building permit for the space."),
        ("Rough-in", "Lines, drains, wiring and ducts go in while walls are open, if you're building."),
        ("Set and connect", "The units are mounted, piped, pressure-tested, evacuated and charged."),
        ("Start-up", "Airflow, temperatures and drainage are tested before the final inspection.")],
    "sections": [
        ("Extend the central system or go ductless?",
         """<p>Adding a duct run looks simple, but your current system was sized for the house as it stood. Extra rooms can leave every room short of air. A provider should measure airflow and check the load before saying yes.</p>
<p>A ductless mini-split has its own outdoor unit and one or more indoor heads. It cools only the space you use, needs a small wall opening and avoids attic ducts. The trade-offs are a visible indoor unit, filters you wash yourself and one more outdoor unit to place.</p>"""),
        ("Getting the size right",
         f"""<p>Rules of thumb such as “one ton per 500 square feet” ignore glass, shade, ceiling height and insulation. The standard method is a Manual J load calculation. Ask to see the result.</p>
<p>The Department of Energy warns that {ext(U["doeguide"], "an oversized unit works less effectively")} than a correctly sized one. In humid weather, short cycles leave moisture behind. The EPA suggests holding {ext(U["epamold"], "indoor humidity below 60 percent, and ideally between 30 and 50 percent")}, so ask how the design handles moisture as well as heat.</p>"""),
        ("Garages and lanais need extra care",
         """<p><strong>Garages:</strong> never connect a garage to the house duct system. Car exhaust, fuel and paint fumes could travel indoors. A separate mini-split avoids that. Insulate the door and ceiling first, or the unit will fight the heat all day.</p>
<p><strong>Lanais:</strong> a screened lanai can't be cooled well. It has to be enclosed, sealed and insulated, and that usually means a building permit of its own. Settle the enclosure before you pick the AC.</p>"""),
        ("Air ducts: design them once, design them well",
         f"""<p>In a new home or a full renovation, the ducts deserve as much attention as the equipment. The Department of Energy puts {ext(U["doe101"], "duct air loss at about 30 percent of a cooling system's energy use")}. Short, sealed and insulated runs, a big enough return and a return path from each bedroom all help. Ask for a leakage test before the ceiling closes.</p>"""),
        ("Where to put the outdoor unit",
         """<p>The condenser needs open space on all sides, a solid level base and a path for service. Keep it away from bedroom windows, dryer vents and roof runoff. Check setback and drainage easements on narrow lots. Many Wesley Chapel communities have an HOA, and some require approval or screening, so send the plan to the association early.</p>""")],
    "cta2": ("Not sure if your current AC can handle another room?", "Call to be connected with a provider who can check its capacity."),
    "cost_h": "What affects AC installation cost",
    "cost": [("System type", "a single-zone mini-split is a smaller job than a ducted system."), ("Number of zones", "each indoor head adds equipment and piping."), ("Line length and route", "long or hidden runs take more labor."), ("Electrical panel", "a full panel may need work before a new circuit fits."), ("Ducts", "new runs cost more once walls and ceilings are closed."), ("Building work", "insulation, windows and drywall are usually priced separately."), ("Permits", "mechanical, electrical and building permits may all apply.")],
    "cost_note": "Ask for a drawing or photos marked with the unit locations, plus a written quote with model numbers and the load calculation.",
    "diy_h": "Before you call",
    "diy_ok": ["Measure the space and ceiling height", "Count windows and note which way they face", "Photograph the electrical panel with its door open", "Check your HOA rules", "Decide how often the space will be used"],
    "diy_pro": ["Refrigerant lines must be connected", "A new circuit is needed", "Ducts will be added or changed", "The room is being enclosed or converted", "You want the maker's warranty, which often requires a licensed contractor"],
    "legal_h": "Permits and code for new AC in Pasco County",
    "legal": f"""<p>Pasco County requires permits for {ext(U["permits"], "all mechanical and all electrical work")}, whatever the cost. An addition or conversion also needs its own building permit. Submissions from {ext(U["forms"], "December 31, 2026 must follow the 9th Edition (2026) Florida Building Code")}.</p>
<p>Self-install mini-split kits don't change this. Handling refrigerant falls under {ext(U["epa608"], "EPA Section 608")}, and Florida requires {ext(U["cilb"], "a licensed air conditioning contractor")} for contracted AC work. Check the license on the {ext(U["dbpr"], "DBPR site")}.</p>""",
    "local": 'Two-car garages turned into gyms and workshops are common requests in Meadow Pointe and Seven Oaks, while larger lots around Quail Hollow and Land O\' Lakes often have detached buildings that need their own system. In Epperson and Watergrass, ask the HOA about outdoor unit placement first. If you already have a system that is worn out, <a href="/services/ac-replacement/">AC replacement</a> is the better page. If you want heating from the same unit, read how <a href="/services/heat-pump-repair/">heat pumps work and fail</a>.',
    "cta3": ("Ready to add cooling to a new space?", "Call to be connected with a local provider for a site visit and a written quote."),
    "faqs": [
        ("What's the difference between AC installation and replacement?", "Installation puts cooling in a space that has none, so it needs new design, wiring and drainage. Replacement swaps worn-out equipment and usually keeps the ducts and circuits."),
        ("Do I need a permit for a mini-split in Pasco County?", "Plan on one. The county requires permits for all mechanical and electrical work regardless of cost, and a mini-split involves both. Your contractor should confirm and apply."),
        ("Can I connect my garage to the house AC?", "No. It can pull exhaust and fumes into the living space, and the system wasn't sized for it. Use a separate ductless unit."),
        ("How big an AC do I need?", "It depends on heat gain, not just square feet. Ask for a Manual J load calculation that covers windows, insulation, shade and ceiling height."),
        ("Is a mini-split or central AC better?", "Mini-splits suit single rooms, garages and additions. Central systems suit whole homes with ducts. Some homes use both."),
        ("Can a screened lanai be air conditioned?", "Not well. Cooled air escapes through the screens. Enclose and insulate the lanai first, with the right permit, then size the AC for it.")],
    "sources": [S_PERMIT, S_FORMS, S_GUIDE, S_DOE, ("U.S. EPA: humidity and mold", U["epamold"]), S_608, S_CILB, S_DBPR],
    "service_type": "Air conditioning installation",
    "about_thing": ("Air conditioning", "https://en.wikipedia.org/wiki/Air_conditioning"),
    "mentions": [WC, ("Duct (flow)", "https://en.wikipedia.org/wiki/Duct_(flow)")],
}

HP_ART = """<figure><svg viewBox="0 0 720 250" width="720" height="250" role="img" aria-labelledby="hp-t">
<title id="hp-t">A heat pump moves heat out of the house in summer and into the house in winter. The reversing valve changes the direction.</title>
<rect x="1" y="1" width="718" height="248" rx="14" fill="#f5fafa" stroke="#d3e2e3" stroke-width="2"/>
<path d="M360 18 V232" stroke="#d3e2e3" stroke-width="2"/>
<g fill="none" stroke="#083a40" stroke-width="5" stroke-linejoin="round"><path d="M38 118 L105 66 L172 118"/><path d="M50 112 V200 H160 V112"/><path d="M398 118 L465 66 L532 118"/><path d="M410 112 V200 H520 V112"/></g>
<g fill="#fff" stroke="#0f5c63" stroke-width="5"><rect x="262" y="138" width="66" height="62" rx="6"/><rect x="622" y="138" width="66" height="62" rx="6"/></g>
<ellipse cx="295" cy="150" rx="22" ry="6" fill="#0f5c63"/><ellipse cx="655" cy="150" rx="22" ry="6" fill="#0f5c63"/>
<path d="M172 168 h70 m-14 -12 l16 12 l-16 12" fill="none" stroke="#b83a1b" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M610 168 h-70 m14 -12 l-16 12 l16 12" fill="none" stroke="#b83a1b" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
<g font-size="17" font-weight="700" font-family="system-ui,sans-serif" fill="#083a40"><text x="24" y="38">Summer: cooling</text><text x="384" y="38">Winter: heating</text></g>
<g font-size="15" font-family="system-ui,sans-serif" fill="#18212b"><text x="168" y="226">Heat moves out</text><text x="532" y="226">Heat moves in</text></g></svg>
<figcaption>The same equipment does both jobs. The reversing valve changes which way the heat moves.</figcaption></figure>"""

HEATPUMP = {
    "slug": "heat-pump-repair",
    "related": ["ac-maintenance", "frozen-ac-coil", "ac-replacement"],
    "title": "Heat Pump Repair in Wesley Chapel, FL | Cooling Pros",
    "desc": f"Heat pump repair in Wesley Chapel, FL: no heat, no cooling, ice, stuck reversing valves and high bills explained. Call {PHONE_DISPLAY}.",
    "h1": "Heat Pump Repair in Wesley Chapel, FL",
    "lead": "One unit heats and cools your home, so one fault can cost you both. One call connects you with an independent local provider who works on heat pumps.",
    "chips": ["Heating & cooling faults", "Ducted & ductless", "Reversing valves & defrost", "Independent local providers"],
    "quick": "Heat pump repair in Wesley Chapel fixes a system that won't heat, won't cool, ices up or runs up the power bill. A heat pump is an air conditioner that can run in reverse, so it has parts a cooling-only system lacks: a reversing valve, a defrost control and backup heat strips.",
    "table_h": "Heat pump symptoms and likely causes",
    "table": {"head": ["What you notice", "Likely causes", "What to do"], "rows": [
        ["Cools, but won't heat (or the reverse)", "Reversing valve, its coil, or thermostat wiring", "Check the mode, then call"],
        ["Air feels lukewarm in winter", "Often normal; may be low refrigerant or failed heat strips", "Give it time, compare with the setpoint"],
        ["Thick ice covers the whole outdoor unit", "Defrost board, sensor or valve fault", "Turn it off and call"],
        ["Light frost that comes and goes", "Normal defrost cycle", "Nothing to fix"],
        ["Steam from the outdoor unit on a cold morning", "Normal defrost cycle", "Nothing to fix"],
        ["Power bill jumps in January", "Heat strips running too much", "Check for “Em Heat” or “Aux” on the thermostat"],
        ["Hums, but won't start", "Capacitor, contactor or compressor", "Turn it off and call"],
        ["Loud whoosh when changing modes", "Reversing valve shifting", "Normal, unless it is new or repeated"]]},
    "cta1": ("Heat pump stuck in one mode?", "Call to reach a local provider who can test the reversing valve and controls."),
    "included_h": "What a heat pump repair visit covers",
    "included": ["Testing in both heating and cooling modes", "Checking the reversing valve and its electrical coil", "Testing the defrost board and temperature sensor", "Measuring heat strip current", "Checking the thermostat setup for a heat pump", "Testing capacitors, contactor and motors", "Checking refrigerant charge and looking for leaks", "Clearing the drain and cleaning coils where needed"],
    "process_h": "How a provider finds the fault",
    "process": [
        ("Confirm the system type", "Heat pump, or a cooling-only AC with heat strips? The label and the wiring show which."),
        ("Reproduce the problem", "The system is run in the mode that fails, then in the other mode."),
        ("Check controls first", "Thermostat settings and low-voltage wiring cause many false alarms."),
        ("Test electrical parts", "Capacitors, contactor, motors, heat strips and the defrost board are measured."),
        ("Test the refrigerant side", "Pressures and temperatures show leaks, blockages or a valve that is stuck halfway."),
        ("Explain the options", "You get the failed part, the cause and the price in writing.")],
    "sections": [
        ("How to tell if you have a heat pump",
         HP_ART + """<p>Many Florida homes have a heat pump, and many owners just call it the AC. Try this on a cool day: set the thermostat to Heat and look outside. If the outdoor unit runs, you have a heat pump. If only the indoor unit runs, you probably have a cooling-only system with electric heat strips.</p>
<p>The thermostat gives another clue. Settings such as “Em Heat” or “Aux Heat” usually mean a heat pump.</p>"""),
        ("Heat pump parts that fail, and how",
         """<h3>Reversing valve</h3><p>This valve switches the direction of the refrigerant. It can stick, leak inside or lose its electrical signal. The coil on the valve is a small repair. The valve itself is a larger one, because the refrigerant must be recovered and the joints brazed.</p>
<h3>Defrost board and sensor</h3><p>In heating mode the outdoor coil can frost over. The defrost control melts it by briefly running in cooling mode. If the control fails, ice builds up until air can't pass.</p>
<h3>Heat strips</h3><p>These are backup electric heaters. If they fail, you may only notice on the coldest nights. If they stick on, the bill climbs quickly.</p>
<h3>Capacitors, contactors and motors</h3><p>These are shared with ordinary air conditioners. See <a href="/">common AC repairs in Wesley Chapel</a> for how they fail in summer.</p>"""),
        ("Why the heat feels cooler than you expect",
         """<p>A heat pump sends out air that is warm but not hot, often below body temperature by the time it reaches you. It runs for longer and heats more gently than a furnace. That isn't a fault by itself.</p>
<p>Call if the house keeps getting colder, if the system never reaches the setpoint on a mild day or if the Aux light stays on. Avoid big night setbacks. Raising the setpoint several degrees at once can switch on the costly heat strips.</p>"""),
        ("Heat pump care for a two-season system",
         f"""<p>A heat pump works in summer and winter, so it gets less rest than a cooling-only unit. ENERGY STAR's {ext(U["estar"], "maintenance checklist")} covers both seasons. <a href="/services/ac-maintenance/">Maintenance visits</a> in spring and fall are a sensible rhythm. Ask for the defrost cycle and the heat strips to be tested in the fall visit, since they aren't used all summer.</p>
<p>Keep plants and mulch at least two feet from the outdoor unit, and change the filter all year.</p>"""),
        ("Repair the heat pump or replace it?",
         f"""<p>Capacitors, sensors, boards and drain clogs are usually worth repairing. A failed compressor, a <a href="/services/ac-refrigerant-leak/">leaking coil</a> or a bad reversing valve on a unit more than 10 years old deserves a second quote. The refrigerant matters too: {ext(U["nahb"], "new systems use R-32 or R-454B")}, and those refrigerants can't go into an R-410A system. The <a href="/services/ac-replacement/">AC replacement guide</a> covers SEER2, rebates and permits. For heat pumps, compare the HSPF2 heating rating as well.</p>""")],
    "cta2": ("Outdoor unit covered in ice?", "Switch it off, don't chip the ice, and call to reach a local provider."),
    "cost_h": "What affects heat pump repair cost",
    "cost": [("The part", "a sensor or capacitor is minor; a reversing valve or compressor is major."), ("Refrigerant work", "sealed-system repairs need recovery, brazing and a recharge."), ("Ducted or ductless", "mini-split boards and motors are often brand-specific."), ("Access", "attic air handlers take more time."), ("Warranty", "parts may be covered for longer if the unit was registered.")],
    "cost_note": "Ask for the failed part, the test result and the price in writing. If a valve or compressor is blamed, ask how it was tested.",
    "diy_h": "Checks you can make yourself",
    "diy_ok": ["Thermostat mode and batteries", "Whether Em Heat was left on by mistake", "Filter condition", "Both breakers, since indoor and outdoor units often have one each", "Leaves around the outdoor unit"],
    "diy_pro": ["It works in one mode only", "Ice covers the whole unit", "A breaker trips twice", "Aux heat runs on mild days", "You hear hissing or see oil on the lines"],
    "legal_h": "Refrigerant, permits and licensing",
    "legal": f"""<p>Federal rules {ext(U["epa608"], "ban the deliberate release of refrigerant")}, and only technicians with EPA Section 608 credentials may work on that side of the system. The EPA also suggests {ext(U["epahome"], "repairing leaks rather than topping off")}.</p>
<p>Repairs to existing equipment are {ext(U["permits"], "exempt from a Pasco County permit")}. Replacing the outdoor or indoor unit isn't. Check the contractor's Florida license on the {ext(U["dbpr"], "DBPR search page")}.</p>""",
    "local": 'Wesley Chapel gets only a short run of cold mornings each year, so heating faults often stay hidden until the first one. Test the heat in early November. All-electric homes in Epperson, Watergrass and Wiregrass Ranch depend on the heat pump for both seasons. In Zephyrhills and Dade City, manufactured homes often use package units, with everything in one outdoor cabinet. If cooling fails in dangerous heat, go to <a href="/services/emergency-ac-repair/">emergency AC repair</a>. For a new heat pump in an added room, see <a href="/services/ac-installation/">AC installation</a>.',
    "cta3": ("Heat pump trouble in Wesley Chapel?", "Call and say which mode has failed. Your call is connected with an independent local provider."),
    "faqs": [
        ("Is a heat pump the same as an AC?", "In cooling mode it works the same way. The difference is a reversing valve that lets it bring heat indoors in winter."),
        ("Why does my heat pump cool but not heat?", "The usual suspects are the reversing valve, its electrical coil or the thermostat wiring. A provider can tell them apart by testing in both modes."),
        ("Should I use emergency heat?", "Only if the heat pump itself has failed. Emergency heat runs the electric strips alone, which costs more. Switch it off once the system is repaired."),
        ("Is ice on a heat pump normal?", "Light frost in cold weather is normal and should clear by itself. Thick ice over the whole unit, or any ice in summer, means something is wrong."),
        ("How long does a heat pump last in Florida?", "It works all year, so wear adds up. The Department of Energy suggests thinking about replacement when a heat pump is more than 10 years old. Good care can stretch that."),
        ("Can a ductless mini-split be repaired?", "Yes. Most are heat pumps. Clogged drains, dirty coils and failed boards are common, and parts are brand-specific, so have the model number ready.")],
    "sources": [S_STAR, S_608, ("U.S. EPA: homeowner refrigerant questions", U["epahome"]), S_GUIDE, S_NAHB, S_PERMIT, S_DBPR],
    "service_type": "Heat pump repair",
    "about_thing": ("Heat pump", "https://en.wikipedia.org/wiki/Heat_pump"),
    "mentions": [WC, ("Reversing valve", "https://en.wikipedia.org/wiki/Reversing_valve"), ("Refrigerant", "https://en.wikipedia.org/wiki/Refrigerant")],
}

PAGES = [EMERGENCY, REPLACEMENT, INSTALLATION, HEATPUMP]
