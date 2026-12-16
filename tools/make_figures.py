#!/usr/bin/env python3
"""Draw the charts from the library's own results (no figure is typed in by hand).

figures/before-the-keys.svg        three worked examples: rent paid ahead, comes back, gone (neutral, CC BY 4.0)
figures/year-one-vs-year-two.svg   example A: what is paid on top of rent in year one and in year two (neutral)
img/before-the-keys-light.svg / -dark.svg   the README hero, the first chart in the Taza palette, light and dark
"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "python"))
import dubai_move_in_costs as m

EX = [("A", "Flat, unfurnished, AED 85,000, 4 cheques, broker", dict(annual_rent=85000, cheques=4)),
      ("B", "Studio, furnished, AED 60,000, 12 cheques, no broker", dict(annual_rent=60000, furnished=True, cheques=12, broker=False, ejari="trustee_centre")),
      ("C", "Villa, unfurnished, AED 240,000, 1 cheque, broker", dict(annual_rent=240000, home="villa", cheques=1, meter="large"))]

THEMES = {
    "neutral": dict(bg="#ffffff", ink="#1a1a1a", sub="#555555", grid="#d9d9d9", rent="#4878b8", back="#3a9e83", gone="#d06a3c", on="#ffffff", hf="#6b7b8c", ej="#b8902a", dw="#8a6bb0"),
    "light": dict(bg="#ffffff", ink="#0f2742", sub="#4a6178", grid="#dbe3ea", rent="#2f6db5", back="#1f9e86", gone="#d0643b", on="#ffffff"),
    "dark": dict(bg="#0d1117", ink="#e8eef4", sub="#a3b4c4", grid="#30363d", rent="#5b9be0", back="#3fbf9f", gone="#e5814f", on="#0d1117"),
}
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"


def money(x):
    return "{:,.0f}".format(x) if x == int(x) else "{:,.2f}".format(x)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")


def write(rel, text):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if not os.path.exists(p) or open(p, encoding="utf-8").read() != text:
        open(p, "w", encoding="utf-8").write(text)
        print("wrote", rel)


def before_keys(theme, credit=True):
    t = THEMES[theme]
    W, H, x0, bw = 900, 430, 40, 820
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}" role="img" aria-labelledby="t d">',
         '<title id="t">Money paid before the keys to a rented home in Dubai, three examples</title>',
         '<desc id="d">For each example, the share of the money paid before moving in that is rent paid ahead, that comes back later (deposits) and that is gone (fees and commission). Figures in force on 17 December 2026.</desc>',
         f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>',
         f'<text x="{x0}" y="38" font-size="21" font-weight="700" fill="{t["ink"]}">What the money paid before the keys is made of</text>',
         f'<text x="{x0}" y="62" font-size="14" fill="{t["sub"]}">Three worked examples, Dubai, official fees in force on 17 December 2026. AED.</text>']
    lx = x0
    for key, lab in (("rent", "Rent paid ahead"), ("back", "Comes back later"), ("gone", "Gone for good")):
        o.append(f'<rect x="{lx}" y="80" width="13" height="13" rx="3" fill="{t[key]}"/><text x="{lx + 19}" y="91.5" font-size="14" fill="{t["ink"]}">{lab}</text>')
        lx += 175
    y = 122
    for code, label, kw in EX:
        b = m.move_in_costs(**kw)["before_keys"]
        o.append(f'<text x="{x0}" y="{y}" font-size="15" font-weight="700" fill="{t["ink"]}">{code}. {esc(label)}</text>')
        o.append(f'<text x="{x0 + bw}" y="{y}" font-size="15" font-weight="700" fill="{t["ink"]}" text-anchor="end">AED {money(b["total"])}</text>')
        x = x0
        yb = y + 10
        for key, part in (("rent", b["rent"]), ("back", b["returned"]), ("gone", b["spent"])):
            w = bw * part / b["total"]
            o.append(f'<rect x="{x:.1f}" y="{yb}" width="{w:.1f}" height="30" fill="{t[key]}"/>')
            pct = part / b["total"] * 100
            if w > 120:
                o.append(f'<text x="{x + 8:.1f}" y="{yb + 20}" font-size="13" font-weight="600" fill="{t["on"]}">{money(part)} · {pct:.0f}%</text>')
            x += w
        small = [(k, p) for k, p in (("back", b["returned"]), ("gone", b["spent"])) if bw * p / b["total"] <= 120]
        if small:
            txt = "  ·  ".join(f'{"comes back" if k == "back" else "gone"} {money(p)} ({p / b["total"] * 100:.1f}%)' for k, p in small)
            o.append(f'<text x="{x0 + bw}" y="{yb + 50}" font-size="13" fill="{t["sub"]}" text-anchor="end">{txt}</text>')
        y += 96
    if credit:
        o.append(f'<text x="{x0}" y="{H - 14}" font-size="12" fill="{t["sub"]}">Source: Taza (https://taza.ae), dubai-move-in-costs · DLD, DEWA, u.ae; deposit and commission are customs (5% / 10%, 5% + VAT) · CC BY 4.0</text>')
    o.append("</svg>")
    return "\n".join(o) + "\n"


def year_two(theme):
    t = THEMES[theme]
    r = m.move_in_costs(85000, cheques=4)
    items = {i["id"]: i["amount"] for i in r["items"]}
    y1 = [("Broker's commission + VAT", items["agency.commission"], "gone"), ("Housing fee", r["year_one"]["housing_fee"], "hf"),
          ("Ejari", items["ejari.registration"], "ej"), ("DEWA activation", items["dewa.activation"], "dw")]
    y2 = [("Housing fee", r["year_two"]["housing_fee"], "hf"), ("Ejari renewal", r["year_two"]["ejari"], "ej")]
    W, H, x0 = 900, 330, 40
    scale = 820 / r["year_one"]["extra_over_rent"]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}" role="img" aria-labelledby="t d">',
         '<title id="t">What a tenant pays on top of rent in year one and year two, example A</title>',
         f'<desc id="d">Unfurnished flat at AED 85,000 a year through a broker. Year one: AED {money(r["year_one"]["extra_over_rent"])} on top of rent ({r["year_one"]["extra_pct_of_rent"]}%). Year two with the same rent: AED {money(r["year_two"]["extra_over_rent"])} ({r["year_two"]["extra_pct_of_rent"]}%).</desc>',
         f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>',
         f'<text x="{x0}" y="38" font-size="21" font-weight="700" fill="{t["ink"]}">On top of rent: year one and year two</text>',
         f'<text x="{x0}" y="62" font-size="14" fill="{t["sub"]}">Example A: unfurnished flat, AED 85,000 a year, broker, same rent in year two. Deposits are left out: they come back.</text>']
    y = 100
    for name, parts, tot, pct in (("Year one", y1, r["year_one"]["extra_over_rent"], r["year_one"]["extra_pct_of_rent"]),
                                  ("Year two", y2, r["year_two"]["extra_over_rent"], r["year_two"]["extra_pct_of_rent"])):
        o.append(f'<text x="{x0}" y="{y}" font-size="15" font-weight="700" fill="{t["ink"]}">{name}: AED {money(tot)}, {pct}% of the rent</text>')
        x = x0
        for lab, v, col in parts:
            w = v * scale
            o.append(f'<rect x="{x:.1f}" y="{y + 10}" width="{max(w, 1.5):.1f}" height="34" fill="{t[col]}" stroke="{t["bg"]}" stroke-width="1"/>')
            x += w
        ly = y + 66
        lx = x0
        for lab, v, col in parts:
            s = f"{lab} {money(v)}"
            o.append(f'<rect x="{lx}" y="{ly - 11}" width="11" height="11" rx="2" fill="{t[col]}"/><text x="{lx + 16}" y="{ly}" font-size="13" fill="{t["ink"]}">{esc(s)}</text>')
            lx += 16 + len(s) * 7.6 + 26
        y += 120
    o.append(f'<text x="{x0}" y="{H - 14}" font-size="12" fill="{t["sub"]}">Source: Taza (https://taza.ae), dubai-move-in-costs · DLD, DEWA, Dubai Municipality via u.ae · commission is a custom · CC BY 4.0</text>')
    o.append("</svg>")
    return "\n".join(o) + "\n"


write("figures/before-the-keys.svg", before_keys("neutral"))
write("figures/year-one-vs-year-two.svg", year_two("neutral"))
write("img/before-the-keys-light.svg", before_keys("light"))
write("img/before-the-keys-dark.svg", before_keys("dark"))
