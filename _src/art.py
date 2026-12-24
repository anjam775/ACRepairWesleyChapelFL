"""Hand-drawn SVG diagrams for the Build 2 service pages."""
INK, TEAL, CORAL, WATER, LINE = "#083a40", "#0f5c63", "#b83a1b", "#4a8fa0", "#d3e2e3"


def fig(id_, h, title, inner, caption):
    return (f'<figure><svg viewBox="0 0 720 {h}" width="720" height="{h}" role="img" aria-labelledby="{id_}">'
            f'<title id="{id_}">{title}</title><rect x="1" y="1" width="718" height="{h - 2}" rx="14" fill="#f5fafa" stroke="{LINE}" stroke-width="2"/>'
            f'{inner}</svg><figcaption>{caption}</figcaption></figure>')


def t(x, y, s, size=15, bold=False, fill="#18212b", anchor="start"):
    w = ' font-weight="700"' if bold else ""
    return f'<text x="{x}" y="{y}" font-size="{size}"{w} font-family="system-ui,sans-serif" fill="{fill}" text-anchor="{anchor}">{s}</text>'


def box(x, y, w, h, title, sub, fill="#fff", stroke=TEAL, ink=INK):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="3"/>'
            + t(x + w / 2, y + h / 2 - 3, title, 15, True, ink, "middle") + t(x + w / 2, y + h / 2 + 17, sub, 13, False, ink if fill != "#fff" else "#18212b", "middle"))


def arrow(x1, y1, x2, y2, c=INK):
    if y1 == y2:
        d = 9 if x2 > x1 else -9
        head = f"M{x2 - d} {y2 - 7} L{x2} {y2} L{x2 - d} {y2 + 7}"
    else:
        head = f"M{x2 - 7} {y2 - 9} L{x2} {y2} L{x2 + 7} {y2 - 9}"
    return f'<path d="M{x1} {y1} L{x2} {y2} {head}" fill="none" stroke="{c}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'


MAINT = fig("mt-t", 190, "A year of AC care: cooling check in early spring, monthly filter and drain checks in summer, heating check in fall",
            f'<path d="M50 96 H670" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M260 96 H520" stroke="{CORAL}" stroke-width="10" stroke-linecap="round"/>'
            + "".join(f'<circle cx="{x}" cy="96" r="15" fill="{c}"/>' for x, c in ((160, TEAL), (590, TEAL)))
            + t(160, 60, "Early spring", 17, True, INK, "middle") + t(160, 138, "Cooling check", 15, False, "#18212b", "middle") + t(160, 158, "and drain cleaning", 15, False, "#18212b", "middle")
            + t(390, 60, "Long cooling season", 17, True, CORAL, "middle") + t(390, 138, "Look at the filter and", 15, False, "#18212b", "middle") + t(390, 158, "drain once a month", 15, False, "#18212b", "middle")
            + t(590, 60, "Fall", 17, True, INK, "middle") + t(590, 138, "Heating check", 15, False, "#18212b", "middle") + t(590, 158, "for heat pumps", 15, False, "#18212b", "middle"),
            "Two visits and a monthly look suit a heat pump that works in both seasons. A cooling-only system can often manage with one visit in spring.")

NOTCOOL = fig("nc-t", 330, "Where to start when an AC runs but does not cool: check whether the outdoor unit runs, then airflow, then ice",
              box(230, 18, 260, 58, "Is the outdoor fan spinning?", "Look, don't touch")
              + arrow(230, 48, 170, 48) + arrow(170, 48, 170, 104) + t(190, 38, "No", 14, True, CORAL)
              + arrow(490, 48, 550, 48) + arrow(550, 48, 550, 104) + t(508, 38, "Yes", 14, True, TEAL)
              + box(40, 108, 260, 60, "Check the breaker once", "Still off: power or capacitor", "#fdf4ee", CORAL)
              + box(420, 108, 260, 60, "Is air strong at the vents?", "Try the closest and farthest")
              + arrow(480, 168, 480, 222) + t(440, 200, "No", 14, True, CORAL)
              + arrow(620, 168, 620, 222) + t(632, 200, "Yes", 14, True, TEAL)
              + box(300, 226, 220, 70, "Airflow problem", "Filter, ice, blower or duct", "#fdf4ee", CORAL)
              + box(536, 226, 168, 70, "Cooling problem", "Needs gauges", "#fdf4ee", CORAL),
              "Two quick questions narrow the fault before anyone opens a panel.")

LEAK = fig("lk-t", 270, "Four places an air conditioner leaks water: the drain line, the drain pan, a thawing coil and sweating ducts or pipes",
           f'<rect x="270" y="34" width="180" height="206" rx="10" fill="#fff" stroke="{INK}" stroke-width="5"/>'
           f'<path d="M296 142 L360 62 L424 142" fill="none" stroke="{TEAL}" stroke-width="8" stroke-linejoin="round"/>'
           f'<path d="M288 158 v16 h144 v-16" fill="none" stroke="{INK}" stroke-width="5"/><rect x="292" y="164" width="136" height="8" fill="#8cc3d1"/>'
           f'<path d="M432 170 h54 v52 h120" fill="none" stroke="{WATER}" stroke-width="9" stroke-linejoin="round"/>'
           f'<path d="M270 60 h-70 v-30" fill="none" stroke="#9fc0c2" stroke-width="20"/>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="14" fill="{CORAL}"/>' + t(x, y + 5, n, 15, True, "#fff", "middle")
                     for x, y, n in ((540, 222, "1"), (300, 192, "2"), (360, 100, "3"), (212, 64, "4")))
           + t(520, 60, "1  Clogged drain line", 15, True) + t(520, 84, "2  Rusted or cracked pan", 15, True)
           + t(520, 108, "3  Coil that is thawing", 15, True) + t(520, 132, "4  Sweating duct or pipe", 15, True)
           + t(290, 222, "Air handler", 14),
           "Where the water starts tells you which repair you need.")

FROZEN = fig("fz-t", 230, "Two reasons a coil freezes: too little warm air crossing it, or too little refrigerant inside it",
             f'<path d="M360 20 V210" stroke="{LINE}" stroke-width="2"/>'
             + t(180, 42, "Too little air", 17, True, INK, "middle") + t(540, 42, "Too little refrigerant", 17, True, INK, "middle")
             + "".join(f'<path d="M{o + 120} 150 l60 -76 l60 76" fill="none" stroke="{TEAL}" stroke-width="8" stroke-linejoin="round"/>'
                       + "".join(f'<circle cx="{o + 120 + dx}" cy="{150 - dy}" r="8" fill="#bfe3ee" stroke="{WATER}" stroke-width="2"/>'
                                 for dx, dy in ((6, 8), (24, 32), (44, 56), (76, 56), (96, 32), (114, 8))) for o in (0, 360))
             + f'<rect x="112" y="166" width="136" height="12" fill="#8f8a7e"/>' + arrow(40, 172, 100, 172, WATER)
             + t(180, 212, "Dirty filter, closed vents, weak blower", 14, False, "#18212b", "middle")
             + f'<path d="M470 130 h-40 v44 h-30" fill="none" stroke="#b8763e" stroke-width="7"/><path d="M430 176 q6 12 0 18 q-6 -6 0 -18" fill="{CORAL}"/>'
             + t(540, 212, "A leak lowers pressure, so the coil gets too cold", 14, False, "#18212b", "middle"),
             "Both look the same from outside. That is why the cause has to be tested, not guessed.")

REFRIG = fig("rf-t", 250, "Common refrigerant leak points: the indoor coil, brazed joints, the line set, service valves and the outdoor coil",
             f'<rect x="40" y="70" width="150" height="130" rx="10" fill="#fff" stroke="{TEAL}" stroke-width="4"/><path d="M66 170 l49 -66 l49 66" fill="none" stroke="{TEAL}" stroke-width="7" stroke-linejoin="round"/>'
             f'<rect x="530" y="70" width="150" height="130" rx="10" fill="#fff" stroke="{TEAL}" stroke-width="4"/><path d="M546 120 h118 M546 138 h118 M546 156 h118 M546 174 h118" stroke="#9fc0c2" stroke-width="5"/><ellipse cx="605" cy="92" rx="44" ry="10" fill="{TEAL}"/>'
             f'<path d="M190 118 H530" stroke="#b8763e" stroke-width="10"/><path d="M190 146 H530" stroke="#b8763e" stroke-width="5"/>'
             + "".join(f'<circle cx="{x}" cy="{y}" r="14" fill="{CORAL}"/>' + t(x, y + 5, n, 15, True, "#fff", "middle")
                       for x, y, n in ((115, 138, "1"), (222, 118, "2"), (360, 132, "3"), (512, 118, "4"), (660, 148, "5")))
             + t(115, 56, "Indoor coil", 15, True, INK, "middle") + t(605, 56, "Outdoor unit", 15, True, INK, "middle")
             + t(360, 226, "1 coil · 2 brazed joint · 3 line set · 4 service valve · 5 outdoor coil", 14, False, "#18212b", "middle"),
             "A leak search checks these points before any refrigerant goes in.")

CAP = fig("cp-t", 240, "A healthy capacitor has a flat top. A failed one often has a domed top or leaking oil.",
          "".join(f'<path d="M{x} 84 v96 a62 16 0 0 0 124 0 v-96" fill="#dfe9ea" stroke="{INK}" stroke-width="4"/>' for x in (110, 420))
          + f'<ellipse cx="172" cy="84" rx="62" ry="16" fill="#f5fafa" stroke="{INK}" stroke-width="4"/>'
          f'<path d="M420 84 q62 -52 124 0 q-62 22 -124 0" fill="#fdf4ee" stroke="{CORAL}" stroke-width="4"/>'
          + "".join(f'<rect x="{x}" y="{y}" width="10" height="18" fill="#b8763e"/>' for x, y in ((142, 66), (167, 64), (192, 66), (450, 48), (477, 40), (504, 48)))
          + f'<path d="M540 120 q10 24 0 34 q-10 -10 0 -34" fill="{CORAL}"/>'
          + t(172, 40, "Flat top", 17, True, TEAL, "middle") + t(482, 26, "Domed top", 17, True, CORAL, "middle")
          + t(258, 130, "Normal shape,", 14) + t(258, 150, "still needs a", 14) + t(258, 170, "meter test", 14)
          + t(566, 130, "Swollen or", 14) + t(566, 150, "leaking: replace", 14) + t(566, 170, "before use", 14),
          "Shape is a clue, not a test. A capacitor can look fine and still be too weak to start a motor.")
