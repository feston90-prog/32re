"""Builds target-list.csv and target-list.xlsx from the data below.
Run:  python3 marketing/1-target-list/build_list.py
"""
import csv
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

HERE = Path(__file__).parent
WEB = "Brand website (checked 1 Dec 2026)"

COLS = ["#", "Brand", "Country", "City", "Website", "Product focus", "Style / materials",
        "Approx. size", "Why they fit", "Role to contact", "Where found", "Priority", "Notes"]

S, M, L, XS = "Small (10-50)", "Mid (50-200)", "Large (200+)", "Micro (<10)"
FOUNDER = "Founder / Creative Director"
HOP = "Head of Product / Product Developer"
SRC = "Sourcing Manager"

# Brand, Country, City, Website, Focus, Style, Size, Why, Role, Source, Priority, Notes
ROWS = [
# ---------------- SCANDINAVIA (40) ----------------
("Nuura", "Denmark", "Copenhagen", "nuura.com", "Pendants, table, floor, wall", "Sculptural metal + glass, brass and painted finishes", S,
 "Lighting-only design brand with complex metal/glass parts - our core skill", HOP, WEB + "; Finnish Design Shop", "A",
 "One of your clients used a Nuura sample as a colour reference - check you are comfortable pitching them"),
("Umage", "Denmark", "Copenhagen", "umage.com", "Pendants, table, floor (flat-pack shades)", "Wood veneer, metal, glass; eco flat-pack", M,
 "Fast-growing lighting brand launching many new SKUs every year", SRC, WEB + "; Finnish Design Shop", "A", ""),
("Herstal", "Denmark", "(check)", "herstal.dk", "Pendants, table, wall, outdoor", "Metal, glass, opal; modern Danish", S,
 "Pure lighting brand, indoor + outdoor - matches our range", HOP, WEB, "A", ""),
("Halo Design", "Denmark", "(check)", "halodesign.dk", "Pendants, table, floor, wall", "Metal, glass, rattan; warm Nordic", S,
 "Mid-market Danish lighting brand with broad, frequently refreshed range", HOP, WEB, "A", ""),
("Frandsen", "Denmark", "(check)", "frandsen.dk", "Pendants, table, wall, portable", "Spun metal, glass, coloured lacquer", S,
 "Long-running Danish lighting brand; spun metal and glass are our strengths", SRC, WEB, "A", ""),
("Design by Us", "Denmark", "Copenhagen", "design-by-us.com", "Pendants, table, floor", "Hand-blown glass, metal; decorative", S,
 "Glass-led lighting collections that need a precise glass + metal partner", FOUNDER, WEB, "A", ""),
("Warm Nordic", "Denmark", "(check)", "warmnordic.com", "Pendants, table, floor + furniture", "Brass, glass, re-editions of Danish classics", S,
 "Re-edition lighting needs exact craftsmanship to original drawings", HOP, WEB, "A", ""),
("New Works", "Denmark", "Copenhagen", "newworks.dk", "Pendants, table, floor, portable + furniture", "Metal, glass, stone; architectural", S,
 "Design-led brand with strong lighting share, uses external makers", HOP, WEB, "A", ""),
("Light-Point", "Denmark", "(check)", "light-point.com", "Indoor + outdoor, wall, ceiling", "Aluminium, steel, minimalist", S,
 "Indoor and outdoor lighting brand - fits our outdoor expertise", SRC, WEB, "A", ""),
("Dyberg Larsen", "Denmark", "(check)", "dyberglarsen.dk", "Pendants, table, outdoor, portable", "Metal, glass, opal; classic Danish", S,
 "Broad range incl. outdoor/portable, cost-conscious but quality-led", SRC, WEB, "A", ""),
("Northern", "Norway", "Oslo", "northern.no", "Pendants, table, floor, portable + furniture", "Metal, glass, playful Nordic", S,
 "Lighting is the core of Northern's range; design-driven", HOP, WEB, "A", ""),
("Pholc", "Sweden", "(check)", "pholc.com", "Pendants, table, wall, floor", "Metal, glass, textile; Scandinavian", S,
 "Lighting-only Swedish brand working with outside designers", HOP, WEB, "A", ""),
("Le Klint", "Denmark", "Odense", "leklint.com", "Pendants, table, floor", "Hand-pleated shades, wood, metal", M,
 "Heritage lighting brand; metal bases and components could be outsourced", SRC, WEB, "B", "Pleating done in-house in Denmark - pitch metal parts/components"),
("&Tradition", "Denmark", "Copenhagen", "andtradition.com", "Lighting + furniture", "Glass, metal, stone; iconic and new designs", M,
 "Design-led, many lighting icons and new launches each year", SRC, WEB + "; Finnish Design Shop", "B", "Larger brand - expect formal supplier audit"),
("Audo Copenhagen", "Denmark", "Copenhagen", "audocph.com", "Lighting, furniture, accessories", "Metal, glass, marble; architectural", M,
 "Strong lighting programme, works with external manufacturers", SRC, WEB, "B", ""),
("Ferm Living", "Denmark", "Copenhagen", "fermliving.com", "Lighting, furniture, decor", "Metal, glass, rattan; warm", M,
 "Large interior brand with growing lighting and decor (candle holders)", SRC, WEB, "B", "Also a fit for our decorative items (steel candle holders)"),
("Normann Copenhagen", "Denmark", "Copenhagen", "normann-copenhagen.com", "Lighting, furniture, accessories", "Bold colours, metal, glass", M,
 "Design-led, launches new lighting regularly", SRC, WEB, "B", ""),
("Vipp", "Denmark", "Copenhagen", "vipp.com", "Lamps, furniture, kitchens", "Steel, aluminium, industrial minimal", M,
 "Steel/aluminium design quality - fits our metalwork and CNC", HOP, WEB, "B", ""),
("Astep", "Denmark", "Copenhagen", "astep.design", "Pendants, table, floor", "Re-editions + new designs; metal, glass", S,
 "Small, design-focused lighting brand with re-editions needing precision", FOUNDER, WEB, "B", ""),
("Kristina Dam Studio", "Denmark", "Copenhagen", "kristinadam.dk", "Lamps, furniture, objects", "Sculptural, metal, stone, wood", S,
 "Designer-led studio brand with metal and lighting objects", FOUNDER, WEB, "B", ""),
("Ebb & Flow", "Denmark", "Copenhagen", "ebbandflow.dk", "Pendants, table, floor, wall", "Glass, metal, colourful", S,
 "Lighting-focused design brand, glass + metal", FOUNDER, WEB, "B", ""),
("Please Wait to be Seated", "Denmark", "Copenhagen", "pleasewaittobeseated.dk", "Lighting, furniture, accessories", "Metal, glass, playful", S,
 "Small design brand with lighting, uses outside production", FOUNDER, WEB, "B", ""),
("AYTM", "Denmark", "(check)", "aytmdesign.com", "Lamps, decor, furniture", "Metal, glass, luxe finishes", S,
 "Decor + lighting brand; fits lighting and candle holders", HOP, WEB, "B", ""),
("Hübsch", "Denmark", "(check)", "hubsch-interior.com", "Lighting, furniture, decor", "Metal, glass, wood; Nordic", M,
 "Wide interior range incl. lighting and metal decor", SRC, WEB, "B", ""),
("Broste Copenhagen", "Denmark", "Copenhagen area", "brostecopenhagen.com", "Lighting, decor, furniture", "Glass, metal, ceramics", M,
 "Interior brand with lamps and many metal/glass decor items", SRC, WEB, "C", "More price-driven - lower priority"),
("Eva Solo", "Denmark", "Måløv", "evasolo.com", "Kitchen, home, outdoor lights", "Steel, glass, functional", M,
 "Design brand with outdoor/solar lighting and metal homeware", SRC, WEB, "C", "Large range; lighting is a small part"),
("Fjordfiesta", "Norway", "Oslo", "fjordfiesta.com", "Furniture + a few lamps", "Re-editions of Norwegian classics", XS,
 "Re-edition brand needing precise small-batch production", FOUNDER, WEB, "C", "Small volumes"),
("Wästberg", "Sweden", "Helsingborg", "wastberg.com", "Table, wall, floor, pendants", "Architect-designed, metal, minimal", S,
 "Premium lighting brand designed by top architects", HOP, WEB, "A", ""),
("Konsthantverk", "Sweden", "Tyringe", "konsthantverk.se", "Pendants, wall, outdoor", "Brass, copper, glass; classic Swedish", S,
 "Lighting maker with brass/outdoor range; may outsource parts", SRC, WEB, "B", "Makes lamps in Sweden - pitch components / capacity"),
("Cooee Design", "Sweden", "(check)", "cooee.se", "Decor, lamps, vases", "Ceramics, metal, glass", S,
 "Decor brand adding lamps and metal objects", HOP, WEB, "B", "Also fit for candle holders"),
("Zero", "Sweden", "(check)", "zerolighting.com", "Pendants, table, wall, outdoor", "Metal, glass, contemporary", S,
 "Swedish lighting brand for home and contract", HOP, WEB, "B", ""),
("Bsweden", "Sweden", "(check)", "bsweden.se", "Architectural + decorative lighting", "Aluminium, minimal", S,
 "Lighting company with aluminium-heavy products - CNC/die casting fit", SRC, WEB, "B", ""),
("Örsjö Belysning", "Sweden", "Nybro", "orsjo.com", "Pendants, wall, table, floor", "Metal, glass, design classics", S,
 "Lighting brand working with Swedish designers", SRC, WEB, "B", "Some production in Sweden"),
("Hem", "Sweden", "Stockholm", "hem.com", "Lighting, furniture, objects", "Bold design, metal, glass", M,
 "Design-led brand with lighting, works with external makers", SRC, WEB, "B", ""),
("Ateljé Lyktan", "Sweden", "Åhus", "ateljelyktan.se", "Pendants, wall, ceiling", "Metal, architectural", M,
 "Long-running lighting brand for public spaces", SRC, WEB, "C", "Part of a larger lighting group"),
("Forming Function", "Sweden", "(check)", "formingfunction.se", "Desk, table, portable lamps", "Minimal, metal, functional", S,
 "Includes former Swedish Ninja lamps - portable/table lighting fit", FOUNDER, WEB, "B", ""),
("Ifö Electric", "Sweden", "Bromölla", "ifoelectric.com", "Outdoor + indoor wall/ceiling", "Glass, cast aluminium, robust", S,
 "Outdoor lighting specialist - fits our outdoor and die casting", SRC, WEB, "B", ""),
("Secto Design", "Finland", "Helsinki", "sectodesign.fi", "Pendants, table, floor", "Birch wood, handmade", S,
 "Finnish lighting brand; metal parts and electrics could be sourced", SRC, WEB, "C", "Wood lamps made in Finland"),
("Innolux", "Finland", "(check)", "innolux.fi", "Pendants, table, floor, wall", "Light-therapy and decorative lamps", S,
 "Finnish lighting brand incl. re-editions of design classics", HOP, WEB, "B", ""),
("Showroom Finland", "Finland", "(check)", "showroomfinland.fi", "Lamps, furniture", "Metal, recycled materials", XS,
 "Small sustainable design brand with lamps", FOUNDER, WEB, "C", "Small volumes"),
# ---------------- GERMANY / AUSTRIA / SWITZERLAND (30) ----------------
("Serien Lighting", "Germany", "Rodgau", "serien.com", "Pendants, table, floor, wall", "Architectural, metal, glass", S,
 "Design lighting brand with architect-designed products", HOP, WEB, "A", ""),
("Nyta", "Germany", "(check)", "nyta.de", "Pendants, table, floor", "Minimal, metal, textile cord", S,
 "Young design lighting brand - needs a flexible maker", FOUNDER, WEB, "A", ""),
("Pulpo", "Germany", "(check)", "pulpoproducts.com", "Lamps, glass objects, furniture", "Hand-blown glass, metal", S,
 "Glass + metal design objects and lamps", FOUNDER, WEB, "A", ""),
("Schneid Studio", "Germany", "(check)", "schneidstudio.com", "Pendants, table, floor", "Wood, metal, textile; handmade feel", XS,
 "Small designer-led lighting studio that needs production partners", FOUNDER, WEB, "A", ""),
("Sompex", "Germany", "(check)", "sompex.de", "Outdoor, portable battery, indoor", "Aluminium, rattan, LED", S,
 "Outdoor and portable battery lamps - exactly our strength", SRC, WEB, "A", ""),
("less'n'more", "Germany", "(check)", "less-n-more.com", "Pendants, table, outdoor, portable", "Minimal, aluminium, LED", S,
 "Minimal LED lighting incl. portable - fits battery and CNC work", FOUNDER, WEB, "A", ""),
("Lambert", "Germany", "Mönchengladbach", "lambert-home.de", "Lamps, furniture, decor", "Metal, glass, classic-luxe", M,
 "Interior brand with large lamp and metal decor range", SRC, WEB, "A", "Also fit for candle holders"),
("Tobias Grau", "Germany", "Rellingen (Hamburg)", "tobias-grau.com", "Table, floor, pendants, office", "High-end LED, aluminium", M,
 "Premium designer lighting with precision aluminium parts", SRC, WEB, "B", ""),
("Midgard", "Germany", "(check)", "midgard.com", "Table, floor, wall (task lights)", "Industrial heritage, steel", S,
 "Heritage task lights - metal precision work", HOP, WEB, "B", "Some production in Germany"),
("Anta", "Germany", "(check)", "anta.de", "Indoor + outdoor lighting", "Minimal, aluminium, steel", S,
 "Indoor/outdoor design lighting - outdoor fit", SRC, WEB, "B", "Website showed a 'coming soon' page - check status"),
("mawa design", "Germany", "(check)", "mawa-design.de", "Table, floor, wall, systems", "Architectural, metal", S,
 "Quality lighting maker; may need component supply", SRC, WEB, "B", "Makes lamps in Germany - pitch components"),
("Licht im Raum", "Germany", "Solingen", "licht-im-raum.de", "Pendants, wall, ceiling", "Minimal, metal, glass", S,
 "Design lighting brand, small team", FOUNDER, WEB, "B", ""),
("Top Light", "Germany", "(check)", "top-light.de", "Pendants, wall, ceiling, spots", "Minimal, metal", S,
 "Lighting company with metal-heavy range", SRC, WEB, "B", ""),
("Tecnolumen", "Germany", "Bremen", "tecnolumen.de", "Table lamps, Bauhaus classics", "Glass, chrome, nickel", S,
 "Bauhaus re-editions need exact glass and metal work", HOP, WEB, "B", ""),
("Oligo", "Germany", "(check)", "oligo.de", "Pendants, systems, spots", "Architectural, aluminium", M,
 "Lighting brand with aluminium/CNC parts", SRC, WEB, "B", ""),
("Escale", "Germany", "(check)", "escale.de", "Wall, ceiling, pendants", "Minimal, metal", S,
 "Design lighting brand, smaller team", HOP, WEB, "B", ""),
("ClassiCon", "Germany", "Munich", "classicon.com", "Furniture + lamps", "Design classics, metal, glass", M,
 "Design-led brand with lamps and metal objects", SRC, WEB, "B", ""),
("e15", "Germany", "(check)", "e15.com", "Furniture + lighting", "Architectural, wood, metal", M,
 "Design brand with lighting; precise metal work needed", SRC, WEB, "B", ""),
("Holtkötter", "Germany", "(check)", "holtkoetter.com", "Table, floor, pendants", "Classic, metal, glass", M,
 "Established German lighting brand", SRC, WEB, "B", ""),
("Sigor", "Germany", "(check)", "sigor.de", "Indoor, portable battery, outdoor", "Modern, metal, LED", M,
 "Has portable battery lamps - our strength", SRC, WEB, "B", ""),
("Occhio", "Germany", "Munich", "occhio.com", "Spots, pendants, table, systems", "Premium LED, aluminium", L,
 "Precision aluminium + LED - big but premium", SRC, WEB, "C", "Large - long supplier process"),
("Ingo Maurer", "Germany", "Munich", "ingo-maurer.com", "Pendants, table, art lighting", "Experimental, mixed materials", M,
 "Iconic design lighting with complex parts", SRC, WEB, "C", "Owned by a larger Italian group"),
("Belux", "Switzerland", "Birsfelden", "belux.com", "Table, floor, pendants, office", "Swiss design, aluminium", M,
 "Swiss design lighting; precision metal", SRC, WEB, "B", ""),
("Baltensweiler", "Switzerland", "(check)", "baltensweiler.ch", "Table, floor, wall", "Minimal, Swiss made", S,
 "Family-owned design lighting; may buy components", SRC, WEB, "C", "Strong 'Swiss made' focus - pitch components"),
("Ribag", "Switzerland", "Safenwil", "ribag.com", "Pendants, wall, ceiling, office", "Architectural, aluminium", M,
 "Aluminium-heavy lighting - CNC/die casting fit", SRC, WEB, "C", "Own Swiss production"),
("Neuco", "Switzerland", "(check)", "neuco.ch", "Indoor + outdoor lighting", "Architectural, metal", S,
 "Swiss lighting with outdoor range", SRC, WEB, "B", ""),
("Woka Lamps Vienna", "Austria", "Vienna", "woka.com", "Pendants, table, wall", "Wiener Werkstätte re-editions, brass, glass", S,
 "Re-edition brass/glass lamps - precision craft", HOP, WEB, "B", ""),
("Kalmar", "Austria", "Vienna", "kalmarlighting.com", "Pendants, table, floor", "Brass, glass, Viennese heritage", S,
 "Heritage lighting brand - brass and glass work", HOP, WEB, "B", ""),
("Bakalowits", "Austria", "Vienna", "bakalowits.com", "Chandeliers, bespoke lighting", "Crystal, brass, luxury", S,
 "Bespoke luxury lighting with complex metal parts", HOP, WEB, "C", "Bespoke, small series"),
("Molto Luce", "Austria", "Wels", "moltoluce.com", "Architectural + decorative", "Minimal, aluminium", M,
 "Lighting brand with aluminium profiles and parts", SRC, WEB, "C", ""),
# ---------------- USA (30) ----------------
("RBW", "USA", "New York (Brooklyn)", "rbw.com", "Pendants, wall, ceiling, table", "Modern LED, metal, glass", M,
 "Design-led LED lighting brand that grew fast", SRC, WEB, "A", ""),
("Pablo Designs", "USA", "San Francisco", "pablodesigns.com", "Table, floor, pendants, portable", "Minimal, LED, textile, metal", S,
 "Design-led lighting incl. portable - matches our battery expertise", HOP, WEB, "A", ""),
("Lostine", "USA", "Philadelphia", "lostine.com", "Pendants, table, floor + objects", "Brass, wood, glass; handmade feel", S,
 "Small design brand with metal/glass lamps and objects", FOUNDER, WEB, "A", ""),
("In Common With", "USA", "New York", "incommonwith.com", "Pendants, table, wall", "Ceramic, glass, metal; craft-led", S,
 "Design-led lighting brand scaling up", FOUNDER, WEB, "A", ""),
("Barebones", "USA", "(check)", "barebonesliving.com", "Portable lanterns, outdoor, garden", "Rugged metal, LED, battery", S,
 "Portable battery and outdoor lights - exactly our strength", SRC, WEB, "A", ""),
("Workstead", "USA", "New York (Brooklyn)", "workstead.com", "Pendants, wall, chandeliers", "Brass, steel, architectural", S,
 "Design studio with lighting line in brass/steel", FOUNDER, WEB, "A", ""),
("Graypants", "USA", "Seattle", "graypants.com", "Pendants, table, floor", "Recycled cardboard, metal", S,
 "Design-led lighting brand, metal parts and electrics", HOP, WEB, "A", ""),
("Roll & Hill", "USA", "New York (Brooklyn)", "rollandhill.com", "Pendants, chandeliers, table", "Designer collections, brass, glass", S,
 "Designer lighting with brass and glass parts", HOP, WEB, "B", ""),
("Allied Maker", "USA", "Ronkonkoma, NY", "alliedmaker.com", "Pendants, wall, table", "Wood, brass, glass", S,
 "Design lighting brand - capacity/components support", FOUNDER, WEB, "B", "Has own US workshop - pitch parts and capacity"),
("Apparatus", "USA", "New York", "apparatusstudio.com", "Pendants, chandeliers, furniture", "Brass, leather, glass; luxury", M,
 "Luxury lighting with precise brass work", SRC, WEB, "B", ""),
("Cedar & Moss", "USA", "(check)", "cedarandmoss.com", "Pendants, wall, ceiling", "Metal, glass, mid-century", S,
 "Lighting-only brand - extra capacity and components", FOUNDER, WEB, "B", ""),
("Schoolhouse", "USA", "Portland, OR", "schoolhouse.com", "Lighting, home goods", "Glass, brass, vintage-inspired", M,
 "Glass shade + metal lighting brand", SRC, WEB, "C", "Makes lighting in Portland"),
("Juniper", "USA", "New York (Brooklyn)", "juniperdesign.com", "Architectural lighting systems", "Minimal, aluminium, LED", S,
 "Architectural LED with CNC/aluminium parts", HOP, WEB, "B", ""),
("Bower Studios", "USA", "(check)", "bowerstudios.com", "Mirrors, lighting, furniture", "Metal, glass, playful", S,
 "Design-led studio with metal/glass products", FOUNDER, WEB, "B", ""),
("Andrew Neyer", "USA", "Cincinnati", "andrewneyer.com", "Pendants, table, objects", "Colourful, metal, felt", XS,
 "Small design brand with lamps", FOUNDER, WEB, "B", ""),
("De Troupe", "USA", "Los Angeles", "detroupe.com", "Lighting, furniture", "Brass, wood, glass", S,
 "Design-led lighting and furniture (formerly Atelier de Troupe)", FOUNDER, WEB, "B", ""),
("David Weeks Studio", "USA", "New York (Brooklyn)", "davidweeksstudio.com", "Chandeliers, pendants, objects", "Sculptural, metal", S,
 "Designer lighting with complex metal parts", FOUNDER, WEB, "B", ""),
("Lindsey Adelman Studio", "USA", "New York", "lindseyadelman.com", "Chandeliers, pendants", "Hand-blown glass, brass; luxury", S,
 "High-end glass + brass lighting", HOP, WEB, "C", "Much made in own studio"),
("Souda", "USA", "New York (Brooklyn)", "souda.co", "Lighting, furniture, objects", "Minimal, metal, glass", S,
 "Design brand with lighting and objects", FOUNDER, WEB, "B", ""),
("Studio Dunn", "USA", "Minneapolis", "studiodunn.com", "Pendants, wall, chandeliers", "Brass, glass, modern", S,
 "Design-led lighting brand, brass/glass", FOUNDER, WEB, "B", ""),
("Ladies & Gentlemen Studio", "USA", "(check)", "ladiesandgentlemenstudio.com", "Lighting, objects", "Glass, metal, playful", XS,
 "Small design studio with lighting", FOUNDER, WEB, "B", ""),
("Fort Standard", "USA", "New York (Brooklyn)", "fortstandard.com", "Lighting, furniture, objects", "Stone, metal, wood", XS,
 "Design studio with lighting and metal objects", FOUNDER, WEB, "C", "Small volumes"),
("Arteriors", "USA", "Dallas", "arteriorshome.com", "Lighting, furniture, decor", "Metal, glass, luxe", L,
 "Large lighting/decor range already made overseas", SRC, WEB, "B", "Larger company - sourcing team"),
("Hubbardton Forge", "USA", "Castleton, VT", "hubbardtonforge.com", "Pendants, wall, outdoor", "Hand-forged steel", L,
 "Big US lighting maker; components or overflow", SRC, WEB, "C", "Own forge in Vermont"),
("Cerno", "USA", "(check)", "cerno.com", "Pendants, table, floor, outdoor", "LED, wood, aluminium", S,
 "Design LED lighting incl. outdoor - aluminium parts", HOP, WEB, "B", "Makes lamps in California - pitch components"),
("Koncept", "USA", "(check)", "koncept.com", "Desk, floor, under-cabinet LED", "Minimal LED, aluminium", S,
 "LED task lamps - aluminium die casting/CNC fit", SRC, WEB, "B", ""),
("Hammerton Studio", "USA", "(check)", "studio.hammerton.com", "Pendants, chandeliers", "Glass, metal, custom", M,
 "Custom glass/metal lighting - components or overflow", SRC, WEB, "C", "Own US production"),
("Niche Modern", "USA", "(check)", "nichemodern.com", "Pendants, chandeliers", "Hand-blown glass", S,
 "Glass pendant brand; metal parts could be sourced", SRC, WEB, "C", "Own US glass production"),
("Urban Electric", "USA", "North Charleston, SC", "urbanelectric.com", "Pendants, wall, outdoor", "Custom metal, luxury", M,
 "High-end custom metal lighting - components", SRC, WEB, "C", "Own US production"),
("Remains Lighting", "USA", "New York", "remains.com", "Pendants, wall, chandeliers", "Brass, nickel, classic luxury", M,
 "Luxury brass lighting - components or overflow", SRC, WEB, "C", "Own US production"),
]

assert len(ROWS) == 100, len(ROWS)

def build():
    rows = [[i + 1, *r[:3], "https://" + r[3], *r[4:]] for i, r in enumerate(ROWS)]
    with open(HERE / "target-list.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(COLS); w.writerows(rows)

    wb = Workbook(); ws = wb.active; ws.title = "Target list"
    ws.append(COLS)
    for r in rows:
        ws.append(r)
    head = PatternFill("solid", fgColor="3A3A38")
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF"); c.fill = head
        c.alignment = Alignment(vertical="center", wrap_text=True)
    fills = {"A": "E3F1E0", "B": "FFF6DD", "C": "F0F0F0"}
    pcol = COLS.index("Priority") + 1
    for row in ws.iter_rows(min_row=2):
        p = row[pcol - 1].value
        row[pcol - 1].fill = PatternFill("solid", fgColor=fills[p]); row[pcol - 1].font = Font(bold=True)
        url = row[COLS.index("Website")]
        url.hyperlink = url.value; url.font = Font(color="1F5FAD", underline="single")
        for c in row:
            c.alignment = Alignment(vertical="top", wrap_text=True)
    widths = [4, 22, 11, 16, 28, 30, 32, 13, 48, 28, 32, 8, 40]
    for i, wdt in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = wdt
    ws.freeze_panes = "C2"; ws.auto_filter.ref = ws.dimensions
    wb.save(HERE / "target-list.xlsx")

    from collections import Counter
    print(Counter(r[1] for r in ROWS)); print(Counter(r[10] for r in ROWS))

if __name__ == "__main__":
    build()
