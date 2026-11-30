# Website Project Brief

_Status: draft from the first interview (2026-11-30). Open questions at the bottom._

## The business
- ODM manufacturing facility in China (ODM only: do not mention OEM anywhere): a one-stop solution from drawing to delivered product.
- **Core category:** high-end lighting: indoor, outdoor, and portable battery-powered lighting (strong expertise in outdoor and battery products).
- **Growing category:** decorative items, e.g. steel candleholders. More categories planned.
- **Markets:** worldwide (strongest in Scandinavia, Germany, United States).
- **Components line:** for some customers we supply only components (CNC machining, forging, die casting and other metal processes), made to their drawing.

## Founder background and tone
- **Tone:** clean facts, approachable and exciting for the customer, with utmost respect and humility. NOT a story or fairy tale.
- Founder: Danish, trained measurement engineer, deep process knowledge.
- Has lived and worked in China for 6 years; founded Prime Solutions in 2022.
- The heart of the factory is quality: every product is checked against the approved sample.
- Excellent communication; as a Scandinavian he understands clients' needs: "we speak the same language".
- Sections: hero, key facts, about us, quality, communication, lighting, components, contact.

## Who the site is for
- **Design companies and brands** worldwide that have ideas, sketches or technical drawings and need a precise, high-quality manufacturer.
- B2B only. Visitors are designers, product developers and sourcing managers.

## What the site must do
**Goal:** convince a design brand that it's safe to trust us with their product, and get them to email us about a project.

- **Primary action:** email us (clear, repeated "Start a project" calls to action that open email).
- Most client work is under **NDA**, so the site leads with **capabilities and process**, not client designs. We only show products we're allowed to show.

## What we can show
- Certifications
- Factory photos / video
- Product portfolio photos (only approved items)
- Client names / logos (only with permission)

## Capabilities
**Materials & processes:**
- Metal work (steel, aluminium, brass: cutting, bending, welding, spinning, CNC)
- Glass (shades, diffusers)
- Finishing (powder coating, plating, brushing, painting, patina)
- Electrical / LED assembly

**Services beyond production:**
- Design engineering (sketch → production-ready drawings)
- Prototyping & samples
- Certification support (CE / UL / ETL etc. for the target market)
- Packaging & shipping to EU / US

**MOQ & lead times:** not shown on site. Discussed per project.

## Look & language
- **Style:** warm Scandinavian, extremely professional. Linen-white background, light oak and warm charcoal, soft lamplight accent, Manrope + Inter type, calm spacing. Visitors should feel no doubt that they want to work with us.
- **Language:** English only.

## Sitemap (multi-page, not a one-pager)
- Home (index): short intro, key facts, links to the five pages
- About us · Quality · Lighting · Components · Contact

## How the site is built
- Edit pages in `site/src/pages/`, shared styles in `site/src/styles.css`.
- Run `python3 site/build.py` → finished site in `site/dist/` (upload that folder to any host).

## Production wording (IMPORTANT)
- Never claim in-house production, "our own factory", "under one roof" or similar.
- Do not mention which steps are or are not done in-house.
- Say instead that every step is managed and controlled directly by us.

## Company facts (from the client, 2026-11-30)
- Name: Prime Solutions Co., Ltd.
- Contact email: Feston@primesolutionscoltd.com
- Established 2022 · 3,000 m² facility · 30 employees
- Certifications: BSCI, CE, UL / ETL, RoHS. **Do not show ISO 9001** (client asked to remove it).

## Competitor notes
**Lumos (lumos.dk, Aarhus, Denmark):** design and sourcing partner plus its own retail lamp shop (Shopify).
- Says it sources through BSCI-certified partners and never claims its own factory. **Our edge: Scandinavian management that controls every step directly.**
- Weak points: mixed B2B and retail message, thin process explanation, one generic form with no file upload, no email or phone shown, no client logos, factory info, numbers or case studies, and some placeholder content.
- Worth matching: a clear one-line promise, a short "how we work" section, CE/RoHS/BSCI on the homepage, lifestyle photography of lamps in interiors.

## Open questions (still needed)
- [ ] Logo, and domain (primesolutionscoltd.com?)
- [ ] 1–2 more competitor websites
- [ ] Which client names/logos we're allowed to show
- [ ] Photos: factory, team, approved products
