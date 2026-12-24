"""Build 2: maintenance and symptom-specific repair pages. One keyword cluster per page (see PLAN.md)."""
import art
from common import U, ext, PHONE_DISPLAY
from services_data import WC, S_PERMIT, S_DBPR, S_CILB, S_DOE, S_GUIDE, S_STAR, S_608, S_NAHB

S_DIAG = ("U.S. Department of Energy: air conditioner diagnostics guideline (PDF)", U["doediag"])
S_HOME = ("U.S. EPA: homeowner refrigerant questions", U["epahome"])
S_MOLD = ("U.S. EPA: a brief guide to mold and moisture (PDF)", U["epaguide"])
AC = ("Air conditioning", "https://en.wikipedia.org/wiki/Air_conditioning")

MAINTENANCE = {
    "slug": "ac-maintenance",
    "title": "AC Maintenance & Tune-Up Wesley Chapel FL | Cooling Pros",
    "desc": f"AC maintenance and tune-ups in Wesley Chapel, FL: what a proper visit covers, when to book and what to do yourself. Call {PHONE_DISPLAY}.",
    "h1": "AC Maintenance & Tune-Up in Wesley Chapel, FL",
    "lead": "A good tune-up finds the weak part in March instead of July. One call connects you with an independent local provider who can check your system.",
    "chips": ["Spring & fall checks", "Central AC, heat pumps & mini-splits", "Drain & coil cleaning", "Independent local providers"],
    "quick": "AC maintenance in Wesley Chapel should include cleaning the coils and drain, testing electrical parts, measuring airflow and checking the refrigerant charge. ENERGY STAR advises a yearly check, with cooling looked at in spring and heating in fall. Homeowners should look at the filter every month.",
    "table_h": "What a tune-up checks, and why it matters",
    "table": {"head": ["Part", "What should happen", "What it prevents"], "rows": [
        ["Condensate drain and pan", "Flushed, with the float switch tested", '<a href="/services/ac-leaking-water/">Water leaks</a> and ceiling stains'],
        ["Capacitor", "Measured with a meter and compared with its label", 'A unit that <a href="/services/ac-capacitor-replacement/">hums but won\'t start</a>'],
        ["Contactor and wiring", "Checked for pitting; connections tightened", "Overheating and sudden shutdowns"],
        ["Indoor and outdoor coils", "Inspected and cleaned", "Long run times and high bills"],
        ["Blower", "Cleaned; motor current measured", 'Weak airflow and a <a href="/services/frozen-ac-coil/">frozen coil</a>'],
        ["Refrigerant charge", "Checked by superheat or subcooling, after airflow", "Compressor strain"],
        ["Thermostat and controls", "Start, run and stop cycles watched", "Short cycling and false faults"]]},
    "art": art.MAINT,
    "cta1": ("Due for a cooling check?", "Call to reach a local provider and ask exactly what the visit includes."),
    "included_h": "How to tell a real tune-up from a quick look",
    "included": ["You get readings, not just a tick list", "The capacitor value is written next to its rated value", "Air temperature is measured at the return and at a supply vent", "The drain is flushed, not only looked at", "Coils are cleaned if they need it, with the price agreed first", "Any suggested repair comes with a photo or a reading", "You aren't pressed to replace the system on the spot"],
    "process_h": "What happens during an AC maintenance visit",
    "process": [
        ("Questions first", "The provider asks about hot rooms, noises, leaks, past repairs and the age of the system."),
        ("Baseline readings", "Temperatures, motor current and capacitor values are taken before anything is changed."),
        ("Outdoor unit", "Debris is cleared, the coil is rinsed and electrical parts are inspected with the power off."),
        ("Indoor unit", "The filter, blower, coil, drain, pan and float switch are checked and cleaned."),
        ("Refrigerant check", "Pressures and temperatures are compared with the maker's target, once airflow is right."),
        ("Second readings", "The system runs again to confirm the work helped."),
        ("Written report", "You keep the readings, which makes next year's visit far more useful.")],
    "sections": [
        ("How often should an AC be serviced in Wesley Chapel?",
         f"""<p>ENERGY STAR suggests {ext(U["estar"], "a check-up every year, in spring for cooling and in fall for heating")}, because contractors get busy once the season starts. How that applies here depends on your equipment:</p>
<ul><li><strong>Cooling-only system:</strong> one full visit in late winter or early spring is a sound minimum.</li>
<li><strong>Heat pump:</strong> it works in both seasons, so two visits make sense. The fall one should test defrost and backup heat. See <a href="/services/heat-pump-repair/">how heat pumps fail</a>.</li>
<li><strong>Ductless mini-split:</strong> wash the filters often, and have the indoor head and drain deep-cleaned as needed.</li>
<li><strong>Homes with pets, renovation dust or a past drain clog:</strong> ask for a drain check partway through summer.</li></ul>"""),
        ("Your monthly five-minute check",
         f"""<p>You can do the most valuable part yourself. The Department of Energy says replacing a dirty filter {ext(U["doe101"], "can cut an air conditioner's energy use by 5 to 15 percent")}.</p>
<ol class="steps"><li><strong>Filter.</strong> Hold it to the light. If you can't see through it, change it.</li>
<li><strong>Drain.</strong> Find where the line exits outside. On a humid day with the AC running, it should drip.</li>
<li><strong>Pan.</strong> Look for standing water or rust under the indoor unit.</li>
<li><strong>Outdoor unit.</strong> Clear leaves and grass clippings, and keep about two feet open around it.</li>
<li><strong>Listen.</strong> A new hum, rattle or slow start is worth a call before it becomes a breakdown.</li></ol>
<p>Never open the electrical panel on the outdoor unit. Parts inside can hold a charge with the power off.</p>"""),
        ("Do you need a maintenance plan?",
         """<p>A plan is a prepaid agreement, not a different kind of tune-up. It can be worth it if you would forget to book, or if you own two systems. Read the terms before you sign up:</p>
<ul><li>How many visits a year, and what is done at each one?</li><li>Is coil cleaning included, or charged as an extra?</li><li>Does it lower the visit charge or repair prices?</li><li>Does it renew by itself, and how do you cancel?</li><li>Does it move with the house if you sell?</li></ul>"""),
        ("Filters: a better rating isn't always better",
         """<p>Filters carry a MERV number. A higher number traps smaller particles, but a dense filter can choke a system that wasn't built for it. That starves the coil of air, and the result can be ice, noise and a shorter blower life.</p>
<p>Use the size printed on the old filter and the highest rating your equipment allows. If someone in the home has allergies, ask whether a wider filter cabinet would let you use a better filter without losing airflow.</p>"""),
        ("New home? Get the first check early",
         """<p>Parts of Epperson, Watergrass and Wiregrass Ranch are only a few years old. New systems can still have low refrigerant charge, a kinked duct or construction dust in the blower. A visit before the builder's warranty ends gives you a record while someone else is still responsible for the fix.</p>
<p>Makers also set their own conditions for parts coverage. Check your booklet for registration dates and service records, and keep every receipt.</p>""")],
    "cta2": ("System struggling already?", "Call before the hottest weeks to be connected with a local provider."),
    "cost_h": "What affects the cost of a tune-up",
    "cost": [("Number of systems", "two-story homes often have two."), ("Type", "multi-head mini-splits take longer to clean."), ("Coil condition", "a badly clogged indoor coil may need to come out."), ("Access", "tight attics slow the work."), ("Season", "spring and fall are easier to book than midsummer.")],
    "cost_note": "Be careful with very low prices. Ask what is included and whether the visit is mainly a sales call. A clear list of tasks beats a cheap headline.",
    "diy_h": "Who should do what",
    "diy_ok": ["Change or wash filters", "Clear plants and leaves around the condenser", "Rinse the outdoor coil gently with a garden hose, power off", "Check that the drain drips outside", "Keep supply and return vents open"],
    "diy_pro": ["Testing capacitors, contactors and motors", "Checking or adding refrigerant", "Cleaning the indoor coil", "Fixing a drain that keeps clogging", "Sealing or repairing ducts"],
    "legal_h": "Do you need a permit or a licensed contractor?",
    "legal": f"""<p>Routine service on existing equipment isn't the kind of mechanical work that needs a Pasco County permit, and the county lists {ext(U["permits"], "AC repair as exempt")}. The person doing it still matters. Florida licenses {ext(U["cilb"], "air conditioning contractors who service and repair systems")}, and you can check a license on the {ext(U["dbpr"], "DBPR site")}. Work on the refrigerant side also calls for {ext(U["epa608"], "EPA Section 608 credentials")}.</p>""",
    "local": 'Oak pollen and grass clippings coat outdoor coils in established areas such as Quail Hollow and Meadow Pointe, so check them after spring. In two-story homes in Seven Oaks, an upstairs air handler sits above finished ceilings, which makes the drain check the most important item on the list. If your system is past 10 years and needs more than a tune-up, compare it with <a href="/services/ac-replacement/">AC replacement in Wesley Chapel</a>.',
    "cta3": ("Want your AC checked before summer?", "Call to be connected with an independent local provider."),
    "faqs": [
        ("What is included in an AC tune-up?", "Cleaning the coils and drain, testing the capacitor, contactor and motors, checking airflow and refrigerant charge, and confirming that the controls work. Ask for the readings in writing."),
        ("When is the best time to book AC maintenance in Florida?", "Late winter to early spring for cooling. Providers have more room then, and there is time to order parts before the heat arrives."),
        ("How often should I change my AC filter?", "Look at it every month and change it when it's dirty. Thin one-inch filters often last one to three months. Thick media filters last longer."),
        ("Can I pour vinegar or bleach into the AC drain?", "Some owners use plain vinegar in the drain opening. Skip bleach near metal parts, never mix products and check your manual first. If the line is already blocked, it needs to be cleared, not just treated."),
        ("Does skipping maintenance void my warranty?", "It can affect a claim if the maker requires proof of service. Terms differ, so check the booklet for your model and keep your receipts."),
        ("Is AC maintenance worth it on an old system?", "Yes, if you plan to keep it another season. Clean coils and a clear drain still help, and the readings tell you when to stop spending on it.")],
    "sources": [S_STAR, S_DOE, S_DIAG, S_PERMIT, S_CILB, S_608],
    "related": ["ac-not-cooling", "ac-leaking-water", "ac-capacitor-replacement"],
    "service_type": "Air conditioning maintenance",
    "about_thing": AC,
    "mentions": [WC, ("Minimum efficiency reporting value", "https://en.wikipedia.org/wiki/Minimum_efficiency_reporting_value")],
}

NOTCOOLING = {
    "slug": "ac-not-cooling",
    "title": "AC Not Cooling Repair in Wesley Chapel, FL | Cooling Pros",
    "desc": f"AC not cooling in Wesley Chapel, FL? See what to check first, what the likely faults are and when to stop running it. Call {PHONE_DISPLAY}.",
    "h1": "AC Not Cooling in Wesley Chapel, FL",
    "lead": "The fan is blowing, but the house keeps getting warmer. Work through the quick checks here, then call to be connected with an independent local provider.",
    "chips": ["Warm air", "Weak airflow", "Can't reach the setpoint", "Independent local providers"],
    "quick": "An AC not cooling in Wesley Chapel usually has one of three problems: the outdoor unit isn't running, too little air is moving, or the system can't move enough heat. Check the thermostat, filter, breaker and outdoor fan first. If you see ice, turn cooling off. Everything beyond that needs test equipment.",
    "table_h": "Match the clue to the likely fault",
    "table": {"head": ["The clue", "What it suggests", "Next step"], "rows": [
        ["Indoor fan runs, outdoor unit is silent", "Tripped breaker, failed contactor or thermostat wiring", "Reset the breaker once"],
        ["Outdoor unit hums, fan is still", "Weak or failed capacitor", '<a href="/services/ac-capacitor-replacement/">Capacitor replacement</a>'],
        ["Air is cool but barely moves", "Clogged filter, dirty blower or a loose duct", "Change the filter, then check again"],
        ["Ice on the copper line", "Low airflow or low refrigerant", '<a href="/services/frozen-ac-coil/">Frozen coil steps</a>'],
        ["Cooling fades over weeks", "A slow refrigerant leak or a dirty coil", '<a href="/services/ac-refrigerant-leak/">Leak search</a>'],
        ["Fine at night, struggles in the afternoon", "Dirty outdoor coil, low charge, duct leaks or heat gain", "Book a test on a hot day"],
        ["Only one room is hot", "Duct, damper or return air problem", "Ask for a duct check"]]},
    "art": art.NOTCOOL,
    "cta1": ("Checked the basics and it's still warm?", "Call to reach a local provider who can test the system."),
    "included_h": "Six things to check before you call",
    "included": ["Thermostat set to Cool, with the setpoint below the room temperature", "Fan set to Auto, since On blows room-temperature air between cycles", "Filter clean and the right way around", "Indoor and outdoor breakers both on", "Supply and return vents open and not blocked by furniture", "Outdoor unit clear of leaves, with its fan spinning"],
    "process_h": "How a provider finds out why it isn't cooling",
    "process": [
        ("Compare air temperatures", "Air entering the return is compared with air leaving a nearby vent. The gap points toward an airflow fault or a cooling fault."),
        ("Check airflow", "Filter, blower, coil and ducts come first, because low airflow makes refrigerant readings misleading."),
        ("Test electrical parts", "The capacitor, contactor, fan motor and compressor are measured."),
        ("Read the refrigerant side", "Superheat and subcooling show a low charge, a blockage or a worn compressor."),
        ("Look for the cause", "A failed part is a symptom. The provider should say why it failed."),
        ("Price the choices", "You get the repair cost in writing, along with its likely life.")],
    "sections": [
        ("Is it broken, or just very hot outside?",
         """<p>On a severe summer afternoon, even a healthy system may run for hours and drift a degree or two above the setpoint. That can be normal. These signs point to a real fault instead:</p>
<ul><li>The house warms up in the morning or evening too.</li><li>It used to hold the same setting in the same weather.</li><li>Air from the vents feels close to room temperature.</li><li>The power bill rose without a change in habits.</li><li>The system runs all night and never catches up.</li></ul>
<p>Don't drop the thermostat to 60. It won't cool faster, and it can help a struggling coil freeze.</p>"""),
        ("Airflow faults: the first suspects",
         f"""<p>Your AC cools by pulling warm house air across a cold coil. Less air means less cooling. A Department of Energy guideline notes that {ext(U["doediag"], "both efficiency and capacity drop when airflow falls too low")}.</p>
<p>A clogged filter is the easy one. Others are a dirty blower wheel, a coil matted with dust, a crushed flexible duct or a return that is too small. In attics, a duct can slip off its collar and cool the insulation instead of the bedroom.</p>"""),
        ("Cooling faults: when the air moves but stays warm",
         f"""<p>If airflow is good, the trouble is on the refrigerant or electrical side. Common causes are a failed capacitor, a dead outdoor fan motor, low refrigerant, a stuck expansion valve or a compressor that has lost its strength.</p>
<p>Ask for proof before you accept “it just needs a top-up.” The same guideline warns that {ext(U["doediag"], "low charge can be wrongly diagnosed when something else is restricting the system")}. Adding refrigerant to a system that isn't low makes it worse.</p>"""),
        ("Humid but cool: a different kind of not cooling",
         f"""<p>Some homes hit the setpoint and still feel sticky. The AC may be too large, so it shuts off before it has removed much water. A fan left on “On” also blows moisture back into the rooms. The EPA suggests {ext(U["epaguide"], "keeping indoor humidity below 60 percent")}. A cheap humidity meter will tell you where you stand.</p>
<p>Fixes range from a fan setting to duct sealing, a slower blower speed or a separate dehumidifier.</p>""")],
    "cta2": ("House still heating up?", "Call to be connected with a local provider, and mention any ice or breaker trips."),
    "cost_h": "What affects the repair cost",
    "cost": [("The cause", "a filter or drain fix is minor; a coil or compressor is major."), ("Diagnosis time", "faults that come and go take longer to find."), ("Parts", "common capacitors and contactors are easy to source; brand-specific boards may not be."), ("Refrigerant", "type and quantity both matter."), ("Age", "on a system over 10 years old, compare a large repair with replacement.")],
    "cost_note": "Ask for the readings behind the diagnosis. If two providers disagree, those numbers settle it.",
    "diy_h": "Keep going, or stop and call?",
    "diy_ok": ["Change the filter", "Reset a breaker one time", "Replace thermostat batteries", "Clear the outdoor unit", "Open closed vents and doors"],
    "diy_pro": ["The breaker trips again", "There is ice or water", "The outdoor unit hums or buzzes", "You smell burning", "Someone at home is sensitive to heat"],
    "legal_h": "Permits and licensing for this repair",
    "legal": f"""<p>Fixing the system you already own is {ext(U["permits"], "exempt from a county permit in Pasco")}. That changes if the answer turns out to be new equipment. Before work begins, look up the contractor on the {ext(U["dbpr"], "Florida license search")} and note the license number on your paperwork.</p>""",
    "local": 'West-facing rooms in newer Epperson and Watergrass homes take strong afternoon sun, since young trees give little shade. In Lexington Oaks and Meadow Pointe, original ducts may be 20 years old or more and are worth testing if one side of the house stays warm. If the house is becoming unsafe, go straight to <a href="/services/emergency-ac-repair/">emergency AC repair</a>. If the problem is small but keeps coming back, <a href="/services/ac-maintenance/">AC maintenance</a> may have been skipped for too long.',
    "cta3": ("AC running but not cooling?", "Call and describe the clues. Your call is connected with an independent local provider."),
    "faqs": [
        ("Why is my AC blowing air but not cold air?", "Either the outdoor unit isn't running or the refrigerant side has a fault. Check the breaker and see whether the outdoor fan spins. If it does and the filter is clean, the system needs testing."),
        ("Should I turn off my AC if it isn't cooling?", "Turn it off if you see ice, hear humming or the breaker trips. Otherwise you can run it for a short time while you check the basics. Running it for days with a fault can harm the compressor."),
        ("How cold should the air from my vents be?", "It should be clearly cooler than the air going into the return, often by 15 to 20 degrees. Humidity and airflow change that figure, so treat it as a rough guide."),
        ("Can a dirty filter really stop cooling?", "Yes. It can cut airflow enough to freeze the coil, and a frozen coil can't cool the house. It is the cheapest thing to rule out."),
        ("Why does my AC work at night but not in the day?", "Daytime heat exposes weak spots such as a dirty outdoor coil, a low charge or leaky ducts. Ask for the test in the afternoon, when the fault shows."),
        ("Does an AC that isn't cooling need refrigerant?", "Not always. Low airflow, a bad capacitor and a blocked valve can look alike. If the charge really is low, there is a leak to find.")],
    "sources": [S_DIAG, S_DOE, S_MOLD, S_GUIDE, S_PERMIT, S_DBPR],
    "related": ["ac-capacitor-replacement", "frozen-ac-coil", "ac-refrigerant-leak"],
    "service_type": "Air conditioner not cooling repair",
    "about_thing": AC,
    "mentions": [WC, ("Thermostat", "https://en.wikipedia.org/wiki/Thermostat")],
}

LEAKING = {
    "slug": "ac-leaking-water",
    "title": "AC Leaking Water Repair, Wesley Chapel, FL | Cooling Pros",
    "desc": f"AC leaking water in Wesley Chapel, FL? Stop the damage, find the source and learn what a lasting drain repair involves. Call {PHONE_DISPLAY}.",
    "h1": "AC Leaking Water Repair in Wesley Chapel, FL",
    "lead": "Water under the air handler or a stain on the ceiling needs action today. Turn the system off, contain the water, then call to be connected with a local provider.",
    "chips": ["Clogged drain lines", "Rusted pans", "Float switches", "Independent local providers"],
    "quick": "An AC leaking water in Wesley Chapel most often has a condensate drain blocked by algae. Other causes are a cracked pan, a coil that froze and is melting, or sweating ducts. Turn the cooling off to stop the flow, soak up the water and have the drain cleared and the float switch tested before you run it again.",
    "table_h": "Where the water is tells you a lot",
    "table": {"head": ["Where you see it", "Likely source", "What usually fixes it"], "rows": [
        ["Floor around a garage or closet unit", "Blocked drain line or full pan", "Clear and flush the line"],
        ["Ceiling below an attic or upstairs unit", "Overflow from the pan", "Clear the line, test the switch, check the pan"],
        ["Water plus ice on the coil", "Thawing after a freeze", '<a href="/services/frozen-ac-coil/">Find why the coil froze</a>'],
        ["Drips from a vent", "Condensation on cold metal, or a duct leak", "Insulation, airflow or humidity control"],
        ["A pipe above a window drips outside", "The backup drain is working", "Clear the main line soon"],
        ["Drips from a mini-split head", "Blocked drain hose or a dirty wheel", "Clean the head and the hose"],
        ["Steady drip at the outdoor drain pipe", "Normal", "Nothing"]]},
    "art": art.LEAK,
    "cta1": ("Water on the floor or ceiling?", "Turn the AC off, then call to reach a local provider."),
    "included_h": "What a lasting drain repair includes",
    "included": ["Vacuuming the line from the outside end", "Flushing it with water until it runs freely", "Checking the slope and supports of the pipe", "Cleaning the pan and looking for rust or cracks", "Checking or fitting the trap where the unit needs one", "Lifting the float switch to prove it shuts the system off", "Adding a cleanout opening if there isn't one", "Running the system long enough to see steady flow outside"],
    "process_h": "What to do in the first ten minutes",
    "process": [
        ("Turn cooling off", "No cooling means no new water. Do this at the thermostat."),
        ("Protect electrics", "If water is near a light fitting, an outlet or the unit's wiring, switch off that breaker and stay clear."),
        ("Contain it", "Use towels, a wet vacuum or a bucket. Move rugs and furniture."),
        ("Deal with a bulging ceiling carefully", "Keep people out from under it. A swollen panel can fall."),
        ("Take photos", "Record the water, the stain and the unit before you clean up."),
        ("Call", "Say where the indoor unit is and whether there is ice, a stain or a full pan.")],
    "sections": [
        ("Why AC drains clog so often here",
         f"""<p>Every hour of cooling pulls water out of humid air. That water runs through a narrow plastic pipe that is dark, wet and warm: good conditions for algae and slime. Dust from the coil adds to it. In a long cooling season, the pipe rarely dries out.</p>
<p>The EPA's advice for homeowners is simple: {ext(U["epaguide"], "keep drip pans clean and drain lines flowing")}. A yearly flush during <a href="/services/ac-maintenance/">AC maintenance</a> prevents most of these calls.</p>"""),
        ("The float switch: small part, big savings",
         f"""<p>A float switch sits in the pan or the drain fitting. When water rises, it cuts the power to the system. Your AC looks dead, but your ceiling stays dry.</p>
<p>The Florida mechanical code has long called for {ext(U["fbcdrain"], "a backup drain, a secondary pan or a water-level shutoff")} where an overflow could damage the building. Older units may have none, or one that has stuck. Ask the provider to show you the switch working before they leave. Never bypass it to get the AC running again.</p>"""),
        ("Water damage and mold: the 48-hour window",
         f"""<p>Stopping the leak is half of the job. The EPA says {ext("https://www.epa.gov/mold/mold-information-slideshow", "wet areas should be dried within 24 to 48 hours")} to prevent mold. Pull back carpet edges, run fans and check inside the closet or attic for wet insulation.</p>
<p>If drywall is soft, the stain is large or the leak has gone on for weeks, you may need a separate drying or mold company. An AC provider fixes the source, not the ceiling.</p>"""),
        ("When clearing the drain isn't enough",
         """<p>A drain that clogs again within weeks has another problem. Common ones are a pipe that sags or slopes the wrong way, a missing trap, too many bends or a pan that has rusted through. On older air handlers the main pan is part of the coil assembly, so replacing it is a larger job. Ask for the price of that repair and compare it with the age of the system.</p>
<p>Sweating is different. If ducts or the copper line drip, the insulation has failed or the indoor humidity is too high.</p>""")],
    "cta2": ("Drain clogged again?", "Call to be connected with a provider who can check the slope, trap and pan."),
    "cost_h": "What affects the cost",
    "cost": [("The source", "a simple clog is one of the cheaper AC repairs."), ("The pan", "a rusted main pan can mean major labor."), ("Access", "attic and upstairs closet units take longer."), ("Extras", "a new float switch or cleanout adds a small part."), ("Damage", "drying, drywall and paint are separate jobs.")],
    "cost_note": "Ask whether the price covers finding out why the line clogged, not only clearing it.",
    "diy_h": "Can you clear an AC drain yourself?",
    "diy_ok": ["Turn the system off and empty the pan", "Find the outdoor end of the drain pipe", "Hold a wet vacuum on that end for a few minutes", "Change a dirty filter", "Watch for a steady drip after restarting"],
    "diy_pro": ["Water is near wiring or lights", "The ceiling is stained or sagging", "The vacuum doesn't bring flow back", "The pan is cracked or rusted", "The clog returns within a few weeks"],
    "legal_h": "Insurance and permits for an AC water leak",
    "legal": f"""<p>Insurers often separate sudden damage from slow leaks and poor upkeep. Policies differ, so report it early, keep your photos and ask for a written cause from the provider. In a townhome or condo, tell the association too if water has reached a neighbor.</p>
<p>Clearing a drain or changing a pan on your present unit counts as {ext(U["permits"], "repair of existing equipment, which Pasco County exempts from permits")}. You can confirm the contractor's {ext(U["dbpr"], "Florida license online")} while you wait.</p>""",
    "local": 'Ground-floor garage units, common in Meadow Pointe and Chapel Pines, usually leak where you can see it. Upstairs closets and attic units in Seven Oaks and Wiregrass Ranch can leak for days before a stain shows. Townhomes near Epperson share walls, so act quickly to protect the home next door. If the AC also stopped cooling, see <a href="/services/ac-not-cooling/">AC not cooling in Wesley Chapel</a>.',
    "cta3": ("Need an AC water leak fixed?", "Call to be connected with an independent local provider serving Wesley Chapel."),
    "faqs": [
        ("Is an AC leaking water an emergency?", "Treat it as urgent if water is reaching a ceiling, wiring or a neighbor's home. If it's a small puddle in the garage, turn the system off and book a visit soon."),
        ("Can I keep using my AC if it's leaking?", "No. More cooling makes more water. Leave it off until the drain runs freely and the float switch has been tested."),
        ("How do I know if the drain line is clogged?", "The pan is full, the outdoor pipe is dry while the AC runs, or the system shuts itself off. A musty smell near the unit is another clue."),
        ("How often should the drain line be flushed?", "At least once a year here. If yours has clogged before, ask for a second flush in midsummer."),
        ("Why does my AC leak only when it rains?", "That may not be the AC. Rain can enter around roof vents, refrigerant lines or flashing and run down to the unit. Tell the provider about the pattern."),
        ("Why is water dripping from my ceiling vent?", "Warm, humid air may be condensing on a cold vent or duct. Poor insulation, low airflow or a gap around the vent box are common causes.")],
    "sources": [S_MOLD, ("U.S. EPA: mold information slideshow", "https://www.epa.gov/mold/mold-information-slideshow"), ("Florida Building Code, Mechanical: condensate rules (Broward County copy, 6th Edition)", U["fbcdrain"]), S_STAR, S_PERMIT, S_DBPR],
    "related": ["frozen-ac-coil", "ac-maintenance", "emergency-ac-repair"],
    "service_type": "Air conditioner water leak repair",
    "about_thing": AC,
    "mentions": [WC, ("Condensation", "https://en.wikipedia.org/wiki/Condensation"), ("Float switch", "https://en.wikipedia.org/wiki/Float_switch")],
}

FROZEN = {
    "slug": "frozen-ac-coil",
    "title": "Frozen AC Coil Repair in Wesley Chapel, FL | Cooling Pros",
    "desc": f"Frozen AC coil in Wesley Chapel, FL? How to thaw it safely, why it froze and which repair stops it coming back. Call {PHONE_DISPLAY}.",
    "h1": "Frozen AC Coil Repair in Wesley Chapel, FL",
    "lead": "Ice on an air conditioner in Florida heat looks odd, but it's common. Thaw it first, then call to be connected with a provider who can find the cause.",
    "chips": ["Ice on the coil", "Frosted copper line", "Weak airflow", "Independent local providers"],
    "quick": "A frozen AC coil in Wesley Chapel means the indoor coil got too cold, either because too little air crossed it or because refrigerant was low. Switch cooling off, set the fan to On and let the ice melt fully. Change the filter. If ice comes back, stop running the system and have it tested.",
    "table_h": "Why AC coils freeze",
    "table": {"head": ["Cause", "Clues", "Repair"], "rows": [
        ["Clogged filter", "Gray, matted filter; weak air at every vent", "New filter"],
        ["Dirty indoor coil", "Filter is clean, but airflow is still weak", "Coil cleaning"],
        ["Blower fault", "Slow, noisy or silent indoor fan", "Motor, capacitor or control repair"],
        ["Closed or crushed ducts", "Some rooms get no air", "Open vents, repair ducts"],
        ["Low refrigerant", "Cooling faded over weeks; hissing or oily spots", '<a href="/services/ac-refrigerant-leak/">Leak repair and recharge</a>'],
        ["Stuck expansion valve or blockage", "Ice returns with a clean filter and good airflow", "Valve or filter-drier replacement"],
        ["Very low thermostat setting", "Set in the 60s on a mild, damp night", "Raise the setpoint"]]},
    "art": art.FROZEN,
    "cta1": ("Ice back after a full thaw?", "Leave cooling off and call to reach a local provider."),
    "included_h": "What a frozen coil repair visit covers",
    "included": ["Confirming the ice is fully melted, because readings are wrong while it's frozen", "Measuring airflow before touching the refrigerant", "Inspecting the filter, blower wheel, coil and ducts", "Checking superheat and subcooling", "Searching for a leak if the charge is low", "Checking the drain pan for overflow after the melt", "Running the system long enough to see that ice doesn't return"],
    "process_h": "How to thaw a frozen AC safely",
    "process": [
        ("Turn cooling off", "Set the thermostat to Off, not to a higher number."),
        ("Set the fan to On", "Moving room air across the coil melts ice faster than waiting."),
        ("Protect the floor", "A coated coil can hold a lot of water. Put towels down and check the pan."),
        ("Change the filter", "Do it now, so the coil gets full airflow when you restart."),
        ("Wait", "Allow several hours. A heavily iced coil can take most of a day."),
        ("Restart and watch", "Run cooling for an hour, then look at the larger copper line. Cool and damp is fine. Frost means stop.")],
    "sections": [
        ("What not to do with a frozen coil",
         """<ul><li><strong>Don't chip or scrape the ice.</strong> The fins and tubing are thin. A small puncture turns a simple fix into a refrigerant leak.</li>
<li><strong>Don't use a heat gun or open flame.</strong> Uneven heat can damage the coil and nearby wiring.</li>
<li><strong>Don't keep cooling.</strong> Ice blocks the air, which makes more ice.</li>
<li><strong>Don't add refrigerant from a kit.</strong> If the problem is airflow, extra refrigerant can harm the compressor. Buying it for a home system also requires EPA credentials.</li></ul>"""),
        ("Airflow or refrigerant? How the cause is proved",
         f"""<p>A Department of Energy guideline lists {ext(U["doediag"], "very low airflow, low charge, restrictions and a faulty expansion valve")} among the causes of coil icing. They look alike from the hallway, so testing order matters.</p>
<p>Airflow comes first. The same document explains that {ext(U["doediag"], "standard charge tests aren't reliable when airflow is too low")}. If a provider reaches for the gauges before looking at the filter and blower, ask why.</p>"""),
        ("Why ice is hard on the compressor",
         f"""<p>The compressor is built to pump vapor. When a coil freezes, liquid refrigerant can travel back to it. The guideline says {ext(U["doediag"], "a fouled coil can freeze and may damage the compressor")}. One short freeze rarely ends a system. Weeks of freezing and thawing can.</p>
<p>That's the reason to act on the first frost, even if the house still feels cool.</p>"""),
        ("How to keep the coil from freezing again",
         """<ul><li>Check the filter monthly, and more often with pets.</li><li>Keep at least most of your supply vents open. Closing rooms off doesn't save much and cuts airflow.</li><li>Keep furniture off the return grille.</li><li>Avoid settings below about 70 on cool, humid nights.</li><li>Have the indoor coil looked at during each <a href="/services/ac-maintenance/">AC tune-up</a>.</li></ul>"""),
        ("Ice on the outdoor unit is a different problem",
         """<p>If the frost is on the outdoor unit in winter while the heat is running, you probably have a heat pump. Light frost there is normal and should clear on its own. Thick ice isn't. The <a href="/services/heat-pump-repair/">heat pump repair page</a> explains the defrost cycle and its faults. In summer, ice on any part of the system is a warning.</p>""")],
    "cta2": ("Not sure if it's airflow or refrigerant?", "Call to be connected with a provider who can test for both."),
    "cost_h": "What affects the cost",
    "cost": [("The cause", "a filter costs little; a new coil costs a lot."), ("Coil cleaning method", "cleaning in place is cheaper than removing the coil."), ("Leak work", "searching, repairing and recharging are separate items."), ("Return visits", "a coil that is still frozen can't be tested, so thaw it first."), ("Warranty", "coils are often covered for longer than labor.")],
    "cost_note": "You can save a wasted visit by starting the thaw as soon as you book. Tell the provider when you turned cooling off.",
    "diy_h": "What you can handle",
    "diy_ok": ["Thaw the coil with the fan", "Change the filter", "Open vents and clear the return", "Raise a very low setpoint", "Mop up and check the pan"],
    "diy_pro": ["Ice returns with a clean filter", "The indoor fan is weak or silent", "You hear hissing or see oily residue", "Water has overflowed", "The coil needs cleaning"],
    "legal_h": "Rules that apply to coil and refrigerant work",
    "legal": f"""<p>Opening the refrigerant circuit is regulated. {ext(U["epa608"], "Section 608 of the Clean Air Act")} bans releasing refrigerant on purpose, and it must be recovered before a coil is replaced. Ask to see the technician's Section 608 card.</p>
<p>Pasco County exempts {ext(U["permits"], "repairs to existing AC equipment")}, but a full air handler swap is mechanical work. If a quote grows into that, ask who will apply for the permit.</p>""",
    "local": 'Mild, damp nights in spring and fall are a common time for coils to freeze here, because people set the AC low to feel dry. In Quail Hollow and Saddlebrook, older air handlers may have years of dust on the coil, and horse lots in Land O\' Lakes add more. In new Wiregrass Ranch homes, look first for closed dampers and construction dust. If the thaw soaked the area around the unit, read <a href="/services/ac-leaking-water/">what to do about an AC water leak</a>.',
    "cta3": ("AC frozen in Wesley Chapel?", "Start the thaw, then call to be connected with an independent local provider."),
    "faqs": [
        ("How long does it take to unfreeze an AC?", "Usually several hours with cooling off and the fan on. A thick block of ice can take most of a day. Don't restart until the coil and the copper line are clear."),
        ("Can I run my AC while the coil is frozen?", "No. It can't cool the house, and it may send liquid refrigerant to the compressor. Use the fan only until the ice is gone."),
        ("Does a frozen coil always mean a refrigerant leak?", "No. A dirty filter or weak airflow is just as likely, and much cheaper to fix. Rule those out first."),
        ("Why did my AC freeze at night?", "The air is cooler, so the coil gets colder. If the filter is dirty or the charge is a little low, that is enough to tip it below freezing."),
        ("Will the AC work normally after it thaws?", "It may for a while. If the cause was a dirty filter and you changed it, that could be the end of it. If not, the ice will come back."),
        ("Can a frozen coil cause water damage?", "Yes. The melting ice can overwhelm the pan, above all in attic units. Watch the area until the thaw is finished.")],
    "sources": [S_DIAG, S_608, ("U.S. EPA: technician and refrigerant sales questions", U["epar410"]), S_STAR, S_PERMIT],
    "related": ["ac-refrigerant-leak", "ac-leaking-water", "ac-maintenance"],
    "service_type": "Frozen evaporator coil repair",
    "about_thing": ("Evaporator", "https://en.wikipedia.org/wiki/Evaporator"),
    "mentions": [WC, AC, ("Thermal expansion valve", "https://en.wikipedia.org/wiki/Thermal_expansion_valve")],
}

REFRIGERANT = {
    "slug": "ac-refrigerant-leak",
    "title": "AC Refrigerant Leak Repair, Wesley Chapel | Cooling Pros",
    "desc": f"AC refrigerant leak repair in Wesley Chapel, FL: signs, leak tests, repair or replace, and why a top-off alone fails. Call {PHONE_DISPLAY}.",
    "h1": "AC Refrigerant Leak Repair in Wesley Chapel, FL",
    "lead": "If your AC was “low on Freon” last summer and is low again, it has a leak. One call connects you with an independent local provider who can look for it.",
    "chips": ["Leak detection", "Coil & line repairs", "R-22, R-410A & newer types", "Independent local providers"],
    "quick": "AC refrigerant leak repair in Wesley Chapel means finding where the system is losing refrigerant, fixing or replacing that part, proving it's sealed and recharging to the maker's target. Refrigerant isn't used up, so a low charge means a leak. Topping it off without a repair only delays the next failure.",
    "table_h": "Signs of a refrigerant leak",
    "table": {"head": ["Sign", "Why it happens", "Could also be"], "rows": [
        ["Cooling fades over weeks or months", "Less refrigerant carries less heat", "A dirty coil"],
        ["Ice on the larger copper line", "Low pressure makes the coil too cold", '<a href="/services/frozen-ac-coil/">Poor airflow</a>'],
        ["Hissing or bubbling", "Gas is escaping, or air is in the line", "Normal pressure settling after shutdown"],
        ["Oily film on a joint or coil", "Oil travels with refrigerant", "Old service residue"],
        ["Longer run times and higher bills", "The system works harder for less cooling", "Duct leaks or hot weather"],
        ["Someone added refrigerant last year", "The leak was never fixed", "Little else"]]},
    "art": art.REFRIG,
    "cta1": ("Topped off last year and warm again?", "Call to reach a local provider who can search for the leak."),
    "included_h": "What proper leak repair includes",
    "included": ["Proof that the charge is low, after airflow has been checked", "A leak search with an electronic detector, bubbles, dye or nitrogen pressure", "A clear answer on which part is leaking", "Recovery of the remaining refrigerant", "Repair or replacement of the leaking part", "A pressure test, then a deep vacuum", "A recharge measured by weight and confirmed by readings", "The refrigerant type and amount written on your invoice"],
    "process_h": "How leak detection and repair works",
    "process": [
        ("Rule out look-alikes", "Airflow and blockages are checked first, since both can mimic a low charge."),
        ("Search", "The provider checks the likeliest points: coils, brazed joints, service valves and rub spots on the line."),
        ("Isolate if needed", "If the leak is slow, the indoor and outdoor halves can be tested apart."),
        ("Decide", "You compare repairing the part, replacing the coil and replacing the system."),
        ("Repair and prove it", "The joint or part is fixed, then held under pressure to show it's tight."),
        ("Recharge", "Air and moisture are pulled out before new refrigerant goes in.")],
    "sections": [
        ("Why “just add some” is poor advice",
         f"""<p>The EPA tells homeowners to {ext(U["epahome"], "have leaks found and repaired instead of topping off")}. It protects the environment and saves you repeat visits. A system that runs low also strains its compressor, which is the part you least want to buy.</p>
<p>There's one fair exception. If a system is at the end of its life and the leak is very slow, a small top-up may carry you to a planned replacement. That should be your choice, made with the numbers in front of you.</p>"""),
        ("Which refrigerant does your AC use?",
         f"""<p>Look at the label on the outdoor unit. The type decides what a repair costs and whether it's sensible.</p>
<div class="tablewrap"><table><thead><tr><th scope="col">On the label</th><th scope="col">Typical age</th><th scope="col">What it means for a leak</th></tr></thead><tbody>
<tr><td>R-22 (HCFC-22)</td><td>Mostly before 2010</td><td>{ext(U["epahome"], "None has been made or imported since January 1, 2020")}. Only recovered supply is left, so large leaks usually mean replacement.</td></tr>
<tr><td>R-410A</td><td>About 2010 to 2025</td><td>Still serviced. Repair often makes sense on a younger system.</td></tr>
<tr><td>R-454B or R-32</td><td>2025 onward</td><td>{ext(U["nahb"], "The current types for new home systems")}. Check the warranty first.</td></tr></tbody></table></div>
<p>These types can't be mixed or swapped. The EPA notes there are {ext(U["epahome"], "no drop-in replacements for R-22")}, so be wary of anyone who offers one without explaining the changes your system would need.</p>"""),
        ("Repair the leak, replace the coil or replace the system?",
         """<ul><li><strong>Repair the spot</strong> when the leak is at a joint, a valve or an exposed line. These are often the simplest fixes.</li>
<li><strong>Replace the coil</strong> when the leak is inside the indoor coil. Patches there tend not to last, and more pinholes may follow. Check the parts warranty.</li>
<li><strong>Replace the system</strong> when the coil has failed on a unit more than 10 years old, or when it uses R-22. The <a href="/services/ac-replacement/">AC replacement guide</a> covers sizing, SEER2 and permits.</li></ul>
<p>Ask for all the options that apply, each with a price and an expected life.</p>"""),
        ("Is a refrigerant leak dangerous?",
         """<p>A slow leak in a normal home is mainly a cooling and equipment problem. Refrigerant is heavier than air, though, and a large release in a small closed space can push out the oxygen. If you hear a loud, steady hiss indoors or someone feels dizzy, leave the room, open windows if you can do so safely and call 911 for any symptoms.</p>
<p>Don't touch leaking refrigerant, because it can cause frostbite. Newer types are mildly flammable, so keep flames and sparks away from a suspected leak.</p>"""),
        ("What causes refrigerant leaks",
         """<p>Copper tubing can corrode from the inside out. Joints can fail where the brazing was thin. Lines that touch metal or concrete wear through as the unit vibrates. String trimmers and shovels do their share of damage too. Good installation, supported lines and a clear space around the outdoor unit all lower the risk.</p>""")],
    "cta2": ("Told you need a new coil?", "Call to be connected with a local provider for a second opinion."),
    "cost_h": "What affects refrigerant leak repair cost",
    "cost": [("Finding it", "a slow leak can take longer to locate than to fix."), ("Where it is", "an exposed joint is easier than a coil or a line in a wall."), ("Refrigerant type", "R-22 costs the most to replace."), ("Amount", "larger systems hold more."), ("Warranty", "a covered coil may still leave labor and refrigerant to pay for.")],
    "cost_note": "Ask for the leak search, the repair and the refrigerant as three separate lines. Ask too what happens if the leak returns.",
    "diy_h": "What a homeowner can and can't do",
    "diy_ok": ["Read the refrigerant type on the label", "Find old invoices that mention added refrigerant", "Change the filter to rule out airflow", "Look for oily spots on exposed lines", "Turn cooling off if there's ice"],
    "diy_pro": ["Any step that opens the system", "Adding refrigerant", "Testing pressures", "Repairing or cutting copper lines", "Removing an old unit"],
    "legal_h": "Federal refrigerant rules and Florida licensing",
    "legal": f"""<p>The EPA says {ext(U["epar410"], "technician credentials are required to buy and work with home AC refrigerants")}, including R-410A. {ext(U["epa608"], "Venting it on purpose is illegal")}, even when a system is being scrapped. You can ask to see the technician's Section 608 card, and you can check the company's {ext(U["dbpr"], "Florida contractor license")} online.</p>
<p>A leak repair on your present system falls under {ext(U["permits"], "Pasco County's exemption for AC repairs")}. A change of condenser or air handler doesn't.</p>""",
    "local": 'Homes from the 2000s in Lexington Oaks and Seven Oaks may be on a second system, so check the label instead of guessing the refrigerant from the age of the house. Some older homes around Quail Hollow, Lutz and Zephyrhills may still run R-22. In Epperson and Watergrass, a leak on a young system should start with a warranty claim. If the house is warm but you see no signs of a leak, start with <a href="/services/ac-not-cooling/">why an AC stops cooling</a>.',
    "cta3": ("Think your AC is leaking refrigerant?", "Call to be connected with an independent local provider."),
    "faqs": [
        ("How do I know if my AC is low on refrigerant?", "You can't tell for sure without gauges. Fading cooling, ice on the copper line and a history of top-ups all point that way. Airflow should be checked first."),
        ("Can I add refrigerant to my own home AC?", "No. Federal rules limit sales for home systems to people with EPA Section 608 credentials. Too much refrigerant is also as harmful as too little."),
        ("How long does an AC last after a top-off?", "It depends on the leak. A tiny one may take a season to show again. A larger one may be back within days."),
        ("Is it worth fixing a leak in an old AC?", "If the leak is at an accessible joint, often yes. If the coil has failed and the system is more than 10 years old, compare the price with replacement."),
        ("Is Freon still available?", "Freon is a brand name many people use for R-22. No new R-22 has been made or imported since 2020, but recovered and cleaned supply is still sold for repairs."),
        ("Does homeowners insurance cover a refrigerant leak?", "Usually not when it comes from wear. A home warranty or the maker's parts warranty is a better place to look. Read the refrigerant limits closely.")],
    "sources": [S_HOME, S_608, ("U.S. EPA: technician and refrigerant sales questions", U["epar410"]), S_NAHB, S_DIAG, S_PERMIT, S_DBPR],
    "related": ["frozen-ac-coil", "ac-not-cooling", "ac-replacement"],
    "service_type": "Air conditioner refrigerant leak repair",
    "about_thing": ("Refrigerant", "https://en.wikipedia.org/wiki/Refrigerant"),
    "mentions": [WC, ("R-410A", "https://en.wikipedia.org/wiki/R-410A"), ("Chlorodifluoromethane", "https://en.wikipedia.org/wiki/Chlorodifluoromethane")],
}

CAPACITOR = {
    "slug": "ac-capacitor-replacement",
    "title": "AC Capacitor Replacement, Wesley Chapel FL | Cooling Pros",
    "desc": f"AC capacitor replacement in Wesley Chapel, FL: symptoms, safety, how it's tested and what else to check. Call {PHONE_DISPLAY}.",
    "h1": "AC Capacitor Replacement in Wesley Chapel, FL",
    "lead": "A humming outdoor unit with a still fan often comes down to one small part. Turn it off, then call to be connected with an independent local provider.",
    "chips": ["Humming, won't start", "Slow or stuck fan", "Condenser & blower capacitors", "Independent local providers"],
    "safety": '<p class="localnote"><strong>Safety first:</strong> don\'t open the outdoor unit. A capacitor can hold a dangerous charge even after the breaker is off. Don\'t push the fan with a stick to get it going either.</p>',
    "quick": "AC capacitor replacement in Wesley Chapel fixes a common reason an outdoor unit hums but won't start. The capacitor gives the compressor and fan motor their starting push. A provider confirms the fault with a meter, safely discharges the old part, fits one with matching ratings and checks why it failed.",
    "table_h": "Symptoms of a failing AC capacitor",
    "table": {"head": ["What you see or hear", "What it means", "Other suspects"], "rows": [
        ["Outdoor unit hums, fan doesn't turn", "The fan motor lacks starting force", "Seized fan motor"],
        ["Fan spins, but the air indoors is warm", "The compressor side may have failed", "Contactor or compressor fault"],
        ["Unit starts late or after several tries", "The capacitor is getting weak", "Loose wiring, low voltage"],
        ["Breaker trips at start-up", "The compressor is stalling", "Compressor or wiring fault"],
        ["Clicking, then silence", "Safety controls stop a failed start", "Contactor or control board"],
        ["Swollen or oily can seen by a technician", "The capacitor has failed", "None"]]},
    "art": art.CAP,
    "cta1": ("Outdoor unit humming?", "Switch it off to protect the compressor, then call to reach a local provider."),
    "included_h": "What a capacitor replacement should include",
    "included": ["Power off at the disconnect and confirmed with a meter", "Safe discharge of the old capacitor", "A measured value compared with the printed rating", "A new part with the same microfarad value and a suitable voltage", "Tight, clean connections", "A check of the contactor, fan motor and compressor current", "A full start and run test"],
    "process_h": "How the diagnosis and repair works",
    "process": [
        ("Listen and look", "The provider notes which motor fails to start."),
        ("Make it safe", "Power is cut and the capacitor is discharged with the right tool."),
        ("Measure", "A meter shows the real value. Most labels allow only a small percentage below the rating."),
        ("Check what's around it", "A worn contactor or a motor drawing too much current can ruin a new capacitor."),
        ("Replace", "The new part is matched, mounted and wired."),
        ("Test under load", "Start-up and running current are measured, and you see the readings.")],
    "sections": [
        ("What an AC capacitor does",
         f"""<p>Electric motors need extra force to start turning. A capacitor stores energy and releases it to get them moving. Carrier's guide describes how it {ext(U["carriercap"], "helps a motor start or run properly")}.</p>
<p>Many outdoor units use one “dual run” capacitor for both the compressor and the fan. That's why one half can fail and leave the other working. The indoor blower may have its own smaller capacitor. Some newer variable-speed systems use electronic controls and don't have the same part at all.</p>"""),
        ("Why this isn't a safe DIY job",
         f"""<p>Videos make it look easy. Carrier warns homeowners {ext(U["carriercap"], "not to open the electrical compartment, discharge a capacitor or try to test one")}. A New Jersey safety report describes {ext(U["nioshcap"], "a worker electrocuted while servicing a live AC unit")}, apparently after touching the capacitor's terminals.</p>
<p>There's a second risk. The wrong value can overheat a motor. Saving a visit charge isn't worth a new compressor.</p>"""),
        ("Why capacitors fail in Florida summers",
         """<p>Heat ages the material inside. An outdoor unit in full sun, running for long hours, gives its capacitor little rest. Frequent starts, power surges from summer storms and a motor that draws too much current all shorten its life. A weak one often shows itself on the first long hot spell, because it was already fading.</p>
<p>That makes the capacitor one of the best things to measure in a spring check. A reading that has slipped gives you time to change it on your schedule. See <a href="/services/ac-maintenance/">what an AC tune-up should cover</a>.</p>"""),
        ("What if a new capacitor doesn't fix it?",
         """<p>If the unit still won't start, the fault is further along. A seized fan motor, a burnt contactor or a compressor that has locked up can all look like a bad capacitor at first. A repeat failure within months is a warning as well: something is stressing the part.</p>
<p>Some providers suggest a “hard start kit” for a tired compressor. It can help in the right case, but it doesn't repair wear. Ask what the current readings show before you agree.</p>"""),
        ("A fair quote for a small part",
         """<p>The part itself is inexpensive. Most of what you pay for is the visit, the diagnosis and safe work. Even so, prices vary a lot, so ask for the visit charge and the repair price separately. Be careful if a failed capacitor suddenly becomes a sales talk about a whole new system. Ask to see the reading.</p>""")],
    "cta2": ("Breaker tripping when the AC starts?", "Leave it off and call to be connected with a local provider."),
    "cost_h": "What affects capacitor replacement cost",
    "cost": [("Visit and timing", "an evening or weekend call may cost more."), ("Type", "single, dual run and start capacitors differ."), ("Related parts", "a pitted contactor is often changed at the same visit."), ("Motor damage", "running a unit that can't start may burn out the fan motor or compressor."), ("Warranty", "a young system may have parts coverage.")],
    "cost_note": "Ask for the old part and its measured value. A good provider won't mind showing you either one.",
    "diy_h": "What you can do safely",
    "diy_ok": ["Turn the system off at the thermostat", "Switch off its breaker", "Note whether the fan, the hum or both stopped", "Clear leaves from around the unit", "Find the model number on the outside label"],
    "diy_pro": ["The unit hums, clicks or buzzes", "The fan needs a push to start", "The breaker trips", "A new capacitor failed within months", "Any panel would have to come off"],
    "legal_h": "Permits and contractor licensing",
    "legal": f"""<p>Swapping a failed capacitor is a repair to existing equipment, so {ext(U["permits"], "Pasco County doesn't ask for a permit")}. The company doing the work should still hold a {ext(U["cilb"], "Florida air conditioning contractor license")}. Look up the contractor in the {ext(U["dbpr"], "state license search")} by name or number.</p>""",
    "local": 'Outdoor units on the south or west side of the house, common on narrow lots in Epperson and Union Park, take the most heat. Trees in Quail Hollow and Lutz give shade but drop debris into the fan. After a storm knocks out power in Zephyrhills or Dade City, listen to the unit when it restarts, because a new hum is an early clue. If the capacitor is fine and the house is still warm, go back to <a href="/services/ac-not-cooling/">AC not cooling</a>. If heat is making someone unwell, see <a href="/services/emergency-ac-repair/">emergency AC repair</a>.',
    "cta3": ("AC humming but not starting?", "Call to be connected with an independent local provider serving Wesley Chapel."),
    "faqs": [
        ("Can my AC run with a bad capacitor?", "It may run badly for a while, but it shouldn't be left that way. Failed starts overheat the motors, and that can turn a small repair into a large one."),
        ("How long does an AC capacitor last?", "There's no fixed life. Many last for years, but heat, surges and frequent starts shorten that. A yearly reading is a better guide than age."),
        ("How long does it take to replace a capacitor?", "The swap itself is short once the fault is confirmed. Testing the other parts takes longer, and it's worth the time."),
        ("Can I start the fan with a stick?", "Please don't. The blades can start without warning, and running the unit that way strains the motor. Turn it off instead."),
        ("Is it the capacitor or the compressor?", "A meter separates them. If the capacitor tests good and the compressor still won't start, the compressor or its wiring is the next suspect."),
        ("What size capacitor does my AC need?", "The one on the maker's label, matched in microfarads and with a voltage rating that is the same or higher. A technician should confirm it, because an earlier repair may have used the wrong one.")],
    "sources": [("Carrier: AC capacitor guide", U["carriercap"]), ("New Jersey case report 92NJ019: worker electrocuted servicing an AC unit (CDC archive, PDF)", U["nioshcap"]), S_STAR, S_PERMIT, S_CILB, S_DBPR],
    "related": ["ac-not-cooling", "emergency-ac-repair", "ac-maintenance"],
    "service_type": "Air conditioner capacitor replacement",
    "about_thing": ("Capacitor", "https://en.wikipedia.org/wiki/Capacitor"),
    "mentions": [WC, AC, ("Motor capacitor", "https://en.wikipedia.org/wiki/Motor_capacitor")],
}

PAGES = [NOTCOOLING, LEAKING, FROZEN, REFRIGERANT, CAPACITOR, MAINTENANCE]
