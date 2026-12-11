# Generates BellavitaData.tsx and BellavitaPM.tsx for the Framer ProductDashboard engine.
# Independent case study by Priya Garg. Not affiliated with Bella Vita / IDAM Natural Wellness Pvt Ltd.
import json, os
U = "10 Dec 2026"
SRC_FIN = "Entrackr, IDAM Natural Wellness FY25 filings (Jan 2026)"
SRC_MKT = "ThePrint (3 Oct 2026) citing Euromonitor and Redseer; BW Retail World (29 Sep 2026)"
SRC_D2CX = "D2CX by Inc42 (19 Dec 2024); Nico Digital (2 Jun 2025)"
SRC_WB = "Bella Vita workbook Phases 1-4 (Notion, Dec 2026): Entrackr (Jan 2026), ThePrint (Oct 2026), Inc42 D2CX (Dec 2024)"

def kpi(label, cls, value, note=None, tone=None, source=SRC_FIN):
    d = {"label": label, "cls": cls, "value": value, "source": source}
    if note: d["note"] = note
    if tone: d["tone"] = tone
    return d

def text(title, cls, items, quote=None, source=SRC_WB, span=None):
    d = {"type": "text", "title": title, "cls": cls, "items": [{"head": h, "body": b, "cls": c} for h, b, c in items], "source": source, "updated": U}
    if quote: d["quote"] = quote
    if span: d["span"] = span
    return d

def bars(title, cls, unit, rows, source, sub=None):
    d = {"type": "bars", "title": title, "cls": cls, "unit": unit, "rows": [{"label": l, "value": v} for l, v in rows], "source": source, "updated": U}
    if sub: d["sub"] = sub
    return d

def table(title, cols, rows, cls, source, span=2, limits=None):
    d = {"type": "table", "span": span, "title": title, "cls": cls, "search": False, "cols": [{"key": k, "label": l} for k, l in cols], "rows": rows, "source": source, "updated": U}
    if limits: d["limits"] = limits
    return d

def cards(title, cards_, cls="H", sub=None, source=SRC_WB, span=2):
    d = {"type": "cards", "span": span, "title": title, "cls": cls, "cards": cards_, "source": source, "updated": U}
    if sub: d["sub"] = sub
    return d

def planned(t):
    return {"type": "planned", "text": t}

DISC = ("Independent case study by Priya Garg. Not affiliated with, endorsed by or based on confidential information from Bella Vita Organic "
        "or IDAM Natural Wellness Pvt Ltd. Bella Vita is a private company: figures marked Verified come from statutory filings as reported by the press. "
        "Conflict note: the author runs UAmore, a D2C fragrance brand in the same price band. No AI backend is connected to this dashboard.")

theme = {
    "fontImport": "https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Jost:wght@400;500;600&display=swap",
    "headFont": "'Cormorant Garamond', Georgia, serif",
    "bodyFont": "'Jost', system-ui, sans-serif",
    "colors": {"cream": "#F7F3EE", "paper": "#FFFFFF", "sand": "#EDE4D8", "forest": "#2A2522", "deep": "#141110",
               "terra": "#B08D57", "terraL": "#D9C29A", "sage": "#6E645C", "rule": "#E3D9CC", "calc": "#5B8C5A",
               "faint": "#F3EDE5", "heatRgb": "176,141,87", "side": "#141110"},
    "palette": ["#B08D57", "#2A2522", "#8C3B4A", "#5B8C5A", "#D9C29A", "#6E645C", "#A9A29B", "#141110"],
    "wordmark": {"text": "BELLA VITA", "font": "'Cormorant Garamond', Georgia, serif", "weight": 600, "italic": False, "upper": True,
                 "tracking": "0.18em", "sideColor": "#D9C29A", "bg": "#141110", "color": "#D9C29A", "size": 40},
    "tagline": "Luxury perfumes, made accessible",
    "sideAccent": "#B08D57",
    "swatches": [{"name": "Noir", "hex": "#141110"}, {"name": "Champagne Gold", "hex": "#B08D57"}, {"name": "Soft Gold", "hex": "#D9C29A"},
                 {"name": "Oud Wine", "hex": "#8C3B4A"}, {"name": "Ivory", "hex": "#F7F3EE"}, {"name": "Taupe", "hex": "#6E645C"}],
    "type": [{"role": "Headlines", "css": "'Cormorant Garamond', Georgia, serif", "weight": 600, "size": 30, "sample": "Luxury, made accessible",
              "note": "Free high-contrast serif close to the luxury-perfume look of Bella Vita packs."},
             {"role": "Body", "css": "'Jost', system-ui, sans-serif", "weight": 400, "size": 16, "sample": "Eau de parfum, 100 ml",
              "note": "Clean geometric sans for UI text."}],
    "identity": ["Logo: spaced uppercase serif 'BELLA VITA' wordmark.", "Colour: black and gold boxes, jewel-tone bottles per scent.",
                 "Voice: aspirational but price-friendly; celebrity and gifting led.",
                 "Hex values are approximations from public packs and site, not official specifications."],
}

overview = {"id": "overview", "label": "Executive Overview", "status": "ready",
  "intro": "Bella Vita Organic (IDAM Natural Wellness, Gurugram) is India's largest D2C-born mass-premium perfume brand. Revenue grew 2.5x to ₹456 Cr in FY25 and it turned profitable. Phases 1-4 are done as desk research; primary research has not been run.",
  "blocks": [
    {"type": "brandkit", "span": 2, "title": "Brand kit", "sub": "Colours and type approximated from public brand touchpoints", "cls": "C", "source": "Public website and packs (Dec 2026)", "updated": U},
    {"type": "kpis", "items": [
        kpi("Operating revenue FY25", "V", "₹456 Cr", "+148% YoY (FY24 ₹184 Cr)", "good"),
        kpi("Profit FY25", "V", "₹25 Cr", "FY24 loss ₹40 Cr", "good"),
        kpi("EBITDA margin FY25", "V", "4.61%"),
        kpi("Ad spend, % of revenue", "C", "19.7%", "₹90 Cr in FY25", "bad"),
        kpi("Total raised", "V", "$58M", "Series A $10M, Ananta Capital, Jul 2021", source="Entrackr (Jan 2026); YourStory (Jul 2021)"),
        kpi("100 ml EDP price", "V", "₹449-549", "vs Skinn ₹2,795-4,995", source="ThePrint (3 Oct 2026)")]},
    {"type": "xy", "title": "Revenue and profit, FY24-FY25", "cls": "V", "labels": ["FY24", "FY25"],
     "series": [{"name": "Revenue ₹ Cr", "values": [184, 456]}, {"name": "Profit ₹ Cr", "values": [-40, 25]}],
     "unit": "₹ Cr", "source": SRC_FIN, "updated": U, "def": "Operating revenue and net profit/loss. FY26 not yet public (10 Dec 2026)."},
    text("Key findings (Phases 1-4)", "V", [
        ("Operating leverage:", "cost per ₹1 of revenue fell from ₹1.24 to ₹0.96 as revenue grew 2.5x.", "V"),
        ("Paid growth:", "ads ₹90 Cr (19.7%); organic traffic down ~30% while paid traffic rose ~137% (Nico Digital, Jun 2025).", "V"),
        ("Channel tax:", "commissions ₹64 Cr + shipping ₹42 Cr = 23% of revenue, before RTO (~15% in FY23).", "C"),
        ("Core problem:", "people can't smell a perfume online, and longevity is the top complaint in reviews.", "H")],
        quote="Smells great for an hour, then it's gone."),
    text("Read first", "V", [
        ("Private company:", "only FY24-FY25 filings are public; FY26 is not out yet.", "V"),
        ("Rejected figures:", "aggregator FY25 numbers (₹818 Cr / ₹1,802 Cr) don't match filings and are not used.", "V"),
        ("Primary research:", "not run. Pain scores and personas are hypotheses.", "H")])]}

market = {"id": "market", "label": "Market Intelligence", "status": "ready",
  "intro": "India's fragrance retail market is about ₹6,640 Cr (2025) and growing ~15% a year; online grows 30-35%. Mass-premium D2C perfume (₹300-1,000 for 100 ml) is the fastest pocket.",
  "blocks": [
    {"type": "kpis", "items": [
        kpi("India fragrance retail 2025", "V", "₹6,640 Cr", "+15% YoY (Euromonitor)", "good", SRC_MKT),
        kpi("Online fragrance growth", "V", "30-35%/yr", "Redseer", "good", SRC_MKT),
        kpi("SAM (online mass-premium)", "H", "~₹2,324 Cr", "35% of TAM, assumption", source=SRC_WB),
        kpi("Bella Vita fragrance revenue", "H", "~₹365 Cr", "~80% of FY25 revenue, assumption", source=SRC_WB),
        kpi("Share of SAM", "C", "~16-21%", "range from assumptions", source=SRC_WB),
        kpi("TAM 2030", "C", "₹12,200-13,400 Cr", "13-15% CAGR", source=SRC_WB)]},
    bars("TAM, SAM, SOM (₹ Cr)", "C", "₹ Cr", [("TAM 2025", 6640), ("SAM 2025", 2324), ("Bella Vita fragrance (est.)", 365)], SRC_WB, "TAM verified; SAM and SOM are assumptions"),
    {"type": "xy", "title": "Fragrance market forecast (₹ Cr)", "cls": "C", "labels": ["2025", "2026", "2027", "2028", "2029", "2030"],
     "series": [{"name": "Low (13%)", "values": [6640, 7503, 8479, 9581, 10827, 12234]}, {"name": "High (15%)", "values": [6640, 7636, 8781, 10099, 11613, 13355]}],
     "unit": "₹ Cr", "source": "Calculated from Euromonitor 2025 base (ThePrint, 3 Oct 2026)", "updated": U, "def": "Simple compound growth, not a forecast by any firm"},
    bars("Price ladder, 100 ml EDP (₹, midpoint)", "V", "₹", [("Fogg (deo-led)", 300), ("Bella Vita", 499), ("Dupe brands", 800), ("Studiowest", 1000), ("Skinn (Titan)", 3895)], SRC_MKT),
    text("Market drivers", "V", [
        ("Premiumisation:", "deodorant users trading up to EDPs at ₹500-1,000.", "V"),
        ("Gifting:", "festive and occasion gifting drives sets and minis.", "V"),
        ("Quick commerce:", "Villain gets ~50% of demand via QC (Indian Startup Times, Jul 2026).", "V"),
        ("Offline returns:", "Wild Stone 18 EBOs, Nykaa Perfumery stores (2026).", "V")])]}

competitor = {"id": "competitor", "label": "Competitor Intelligence", "status": "ready",
  "intro": "Bella Vita leads D2C perfume on scale and price. Rivals attack from below (deo brands, dupes), from the side (men's grooming D2C) and from above (Titan Skinn).",
  "blocks": [
    table("Competitor benchmarks", [("label", "Company"), ("rev", "Revenue"), ("period", "Period"), ("profit", "Profit"), ("pos", "Positioning")], [
        {"label": "Bella Vita", "rev": "₹456 Cr", "period": "FY25", "profit": "PAT ₹25 Cr", "pos": "Mass-premium EDP, ₹449-549"},
        {"label": "The Man Company", "rev": "₹154 Cr", "period": "FY25", "profit": "Loss ₹22 Cr", "pos": "Men's grooming + fragrance"},
        {"label": "Skinn (Titan)", "rev": "Target ₹1,000 Cr", "period": "FY30 goal", "profit": "n/a", "pos": "Premium, ₹2,795-4,995"},
        {"label": "Villain", "rev": "n/a", "period": "-", "profit": "n/a", "pos": "Men's fragrance, ~50% QC"},
        {"label": "Wild Stone", "rev": "n/a", "period": "-", "profit": "n/a", "pos": "Deo-to-EDP, 18 EBOs"},
        {"label": "Fogg (Vini)", "rev": "₹100 Cr (2012 launch yr)", "period": "2012", "profit": "n/a", "pos": "Mass deo, trade-up base"}],
        "V", "Entrackr (Jan & Feb 2026), BW Retail World (29 Sep 2026), Indian Startup Times (27 Jul 2026), Retail4Growth (23 Mar 2026), ThePrint (3 Oct 2026)",
        limits="Periods differ; many rivals are private and undisclosed."),
    bars("Web traffic mix, bellavitaorganic.com (K visits/mo)", "V", "K", [("Organic", 89), ("Paid", 74.3)], "Nico Digital (2 Jun 2025)", "Organic −30%, paid +137%"),
    {"type": "kpis", "items": [
        kpi("Channel split FY23 (D2C/market/offline)", "V", "45/40/15", source=SRC_D2CX),
        kpi("Tier 2/3 share of orders", "V", "~60%", source=SRC_D2CX),
        kpi("SKUs (FY23)", "V", "72", "10L+ units/month", source=SRC_D2CX),
        kpi("RTO rate (FY23)", "V", "~15%", tone="bad", source=SRC_D2CX)]},
    text("Digital and brand presence", "V", [
        ("Celebrity-led:", "Milind Soman and other ambassadors; heavy Meta and influencer spend.", "V"),
        ("Retention:", "+57% retention and 12x WhatsApp ROI reported by its agency.", "V"),
        ("Offline:", "mall kiosks and Nepal launch (Aug 2024).", "V"),
        ("Weak spot:", "no signature scent people ask for by name; catalogue is wide.", "H")], source=SRC_D2CX)]}

customer = {"id": "customer", "label": "Customer Intelligence", "status": "ready",
  "intro": "Buyers love the price and the box, then doubt the longevity. The biggest barrier is blind-buying a scent online. Scores are desk-research hypotheses until a survey is run.",
  "blocks": [
    bars("Pain point severity (1-5)", "H", "score", [("Blind-buy risk", 4.5), ("Longevity", 4.3), ("Choice overload", 3.6), ("Discount distrust", 3.4), ("Authenticity", 3.0), ("Packaging", 2.6)], SRC_WB, "Desk-research scoring, not survey data"),
    bars("Amazon review sample", "V", "", [("NPS (n=30)", 40)], "Kimola Amazon review analysis (2025), small sample", "Longevity is the top complaint"),
    text("Jobs to be done", "H", [
        ("First perfume:", "smell expensive on a student or first-job budget.", "H"),
        ("Gifting:", "a gift that looks premium without a premium price.", "H"),
        ("Office wear:", "a scent that lasts a workday.", "H"),
        ("Dupe hunter:", "a known luxury profile at a fraction of the price.", "H")],
        quote="I can't smell it before I buy, so I just pick whatever's on offer.")]}

financial = {"id": "financial", "label": "Financial Intelligence", "status": "ready",
  "intro": "FY25 cost structure from statutory filings. Materials and ads are the two big lines; marketplace commissions and shipping take another 23%.",
  "blocks": [
    {"type": "xy", "title": "Revenue vs total expenses (₹ Cr)", "cls": "V", "labels": ["FY24", "FY25"],
     "series": [{"name": "Revenue", "values": [184, 456]}, {"name": "Expenses", "values": [228, 437.5]}], "unit": "₹ Cr", "source": SRC_FIN, "updated": U,
     "def": "FY24 expenses calculated as 1.24 × revenue"},
    bars("FY25 expense mix (₹ Cr)", "V", "₹ Cr", [("Materials", 171), ("Ads", 90), ("Commission", 64), ("Shipping", 42), ("Employees", 42), ("Other", 28.5)], SRC_FIN),
    table("Unit economics (estimates)", [("label", "Metric"), ("value", "Value"), ("basis", "Basis")], [
        {"label": "AOV", "value": "~₹900", "basis": "Hypothesis from basket of 2 x 100 ml"},
        {"label": "CAC", "value": "~₹300", "basis": "₹90 Cr ads ÷ ~30 lakh assumed new customers"},
        {"label": "CLV", "value": "~₹960", "basis": "Assumed repeat and gross margin"},
        {"label": "CLV:CAC", "value": "~3.2x", "basis": "Calculated from the above"}], "H", SRC_WB, limits="Not disclosed by the company; all assumptions."),
    {"type": "kpis", "items": [
        kpi("Cost per ₹1 revenue", "V", "₹0.96", "FY24 ₹1.24", "good"),
        kpi("Materials, % revenue", "C", "37.5%"),
        kpi("Commission + shipping", "C", "23.2%", tone="bad"),
        kpi("Cash at FY25 end", "V", "₹4 Cr", tone="bad")]}]}

ai = {"id": "ai", "label": "AI Architecture", "status": "planned", "blocks": [planned("Target architecture is Phase 6 work and starts after Priya approves Phase 5 (product selection).")]}
strategy = {"id": "strategy", "label": "Product Strategy", "status": "planned", "blocks": [planned("Phase 5: opportunity scoring and product selection. Not started.")]}
roadmap = {"id": "roadmap", "label": "Roadmap", "status": "planned", "blocks": [planned("Phase 5-6 roadmap and PRD. Not started.")]}
analytics = {"id": "analytics", "label": "Analytics", "status": "planned", "blocks": [planned("Phase 9 metrics and experiment design. Not started.")]}
recs = {"id": "recs", "label": "Recommendations", "status": "planned", "blocks": [planned("Phase 12 recommendations. Not started.")]}

autopsy = {"id": "autopsy", "label": "Brand Autopsy", "status": "ready",
  "intro": "Verdict first: a brilliant growth machine with a narrow moat. Score 7.2/10. Full autopsy lives in Notion.",
  "blocks": [
    text("Verdict and hot takes", "O", [
        ("Verdict:", "Bella Vita won on price, packaging and paid reach; it has not yet built a scent people ask for by name.", "O"),
        ("Hot take:", "the next ₹500 Cr comes from trust (try-before-buy, honest longevity), not from more ads.", "O"),
        ("Hot take:", "a ₹199 discovery kit is the cheapest CAC cut available.", "O"),
        ("Moat:", "narrow (2/5): price and scale can be copied by Titan, Vini or a QC-native brand.", "O")],
        quote="Luxury made accessible is a price point, not a moat."),
    table("Scorecard (1-10)", [("label", "Dimension"), ("score", "Score")], [
        {"label": "Brand clarity", "score": "7"}, {"label": "Product innovation", "score": "6"}, {"label": "Marketing", "score": "8"},
        {"label": "Business model", "score": "8"}, {"label": "Moat", "score": "5"}, {"label": "Scalability", "score": "7"},
        {"label": "Execution", "score": "9"}, {"label": "Overall", "score": "7.2"}], "O", "Bella Vita — Brand Autopsy (Notion, Dec 2026)", span=1)]}

DATA = {"name": "Bella Vita", "focus": "D2C mass-premium fragrance and personal care", "accent": "#B08D57", "liveSlug": "bellavita",
        "theme": theme, "asOf": U, "entities": ["Bella Vita", "The Man Company", "Skinn (Titan)", "Villain", "Wild Stone", "Fogg"],
        "disclosure": DISC, "tabs": [overview, market, competitor, customer, financial, ai, strategy, roadmap, analytics, recs, autopsy]}

# ---------------- PM tabs ----------------
C = "Working concept: Bella Vita Scent Confidence (hypothesis until Phase 5)"
PM = [
 {"id": "pm-lifecycle", "group": "Product management", "label": "Product Lifecycle", "status": "ready",
  "intro": "Lifecycle for the working concept Scent Confidence, a hypothesis until Phase 5: a ₹199 discovery kit plus honest longevity ratings (non-AI, ships first), then a scent finder that maps tastes and known perfumes to Bella Vita scents.",
  "blocks": [
   {"type": "stages", "span": 2, "title": "Lifecycle plan: Scent Confidence", "sub": "Click a stage for activities, exit gate and metrics", "cls": "H", "stages": [
     {"name": "Conceive", "status": "now", "what": "Turn blind-buy risk and longevity doubt into a concept.", "cls": "H", "fields": [
       {"k": "Inputs", "v": ["Phases 1-4 desk research (done)", "Longevity = top review complaint", "Organic traffic −30%"]},
       {"k": "Exit gate", "v": "Survey n≥400 confirms blind-buy is a top-3 barrier"}]},
     {"name": "Plan", "status": "next", "what": "Size, check margin of a ₹199 kit, write the PRD.", "cls": "H", "fields": [
       {"k": "Sizing", "v": "~₹365 Cr fragrance revenue (est.); ~30 lakh new buyers/yr (assumed)"},
       {"k": "Exit gate", "v": "Kit-to-full-size conversion ≥25% in a pilot"}]},
     {"name": "Develop", "status": "next", "what": "MVP: 6-vial kit with credit back, longevity hours on PDPs, 5-question scent finder.", "cls": "H", "fields": [
       {"k": "MVP scope", "v": ["Discovery kit with ₹199 credit", "Tested longevity hours per scent", "Rule-based scent finder"]},
       {"k": "Not in MVP", "v": "AI scent description generation"}]},
     {"name": "Test", "status": "later", "what": "A/B test on D2C site: finder + kit vs control.", "cls": "H", "fields": [
       {"k": "Metrics", "v": ["Conversion", "Return/RTO rate", "Repeat in 90 days"]}]},
     {"name": "Launch", "status": "later", "what": "D2C first, then marketplaces and kiosks with tester strips.", "cls": "H", "fields": [
       {"k": "Channels", "v": ["Website", "WhatsApp", "Mall kiosks"]}]},
     {"name": "Deliver", "status": "later", "what": "Scale kits to QC and gifting season.", "cls": "H", "fields": [{"k": "Ops", "v": "Vial filling capacity, QC listings"}]},
     {"name": "Retire", "status": "later", "what": "Prune scents that never convert from the kit.", "cls": "H", "fields": [{"k": "Rule", "v": "Bottom 10% of kit-to-full-size conversion for 2 quarters"}]}]},
   {"type": "plc", "span": 2, "title": "Bella Vita portfolio on the product life cycle", "sub": "Placement is analyst judgement", "cls": "H", "items": [
     {"name": "Eau de parfum 100 ml", "short": "EDP 100 ml", "stage": "Growth", "t": 0.7, "note": "Core of ₹456 Cr", "move": "Signature scent", "cls": "H"},
     {"name": "Gift sets", "short": "Gift sets", "stage": "Growth", "t": 0.5, "note": "Festive peaks", "move": "Personalised sets", "cls": "H"},
     {"name": "Minis / travel", "short": "Minis", "stage": "Introduction", "t": 0.7, "note": "Trial format", "move": "Discovery kit", "cls": "H"},
     {"name": "Body care", "short": "Body care", "stage": "Introduction", "t": 0.5, "note": "Line extension", "move": "Scent layering", "cls": "H"},
     {"name": "Deodorants", "short": "Deos", "stage": "Maturity", "t": 0.3, "note": "Crowded mass shelf", "move": "Hold", "cls": "H"}],
    "source": SRC_WB, "updated": U}]},
 {"id": "pm-upstream", "group": "Product management", "label": "Portfolio & Upstream Strategy", "status": "ready",
  "intro": "Where the concept fits the business: mass-premium price, wide catalogue, paid acquisition.", "blocks": [
   text("Vision and value alignment", "V", [("Promise:", "luxury perfumes made accessible.", "V"), ("Profit:", "FY25 PAT ₹25 Cr at 4.6% EBITDA.", "V"),
        ("Test for every concept:", "does it lower blind-buy risk or CAC?", "H")], quote="Luxury, made accessible."),
   table("Portfolio map and fit", [("label", "Line"), ("role", "Role"), ("fit", "Fit with concept")], [
     {"label": "EDP 100 ml", "role": "Cash engine", "fit": "High"}, {"label": "Gift sets", "role": "Seasonal star", "fit": "Medium"},
     {"label": "Minis", "role": "Trial", "fit": "High"}, {"label": "Body care", "role": "Question mark", "fit": "Low"}], "H", SRC_WB, span=1),
   cards("New product concepts to grow profit", [
     {"head": "Discovery kit", "tag": "Non-AI · ships first", "body": "6 vials for ₹199, credited against a full bottle.", "bullets": ["Lever: lower CAC, fewer returns", "Risk: vial cost"], "cls": "H"},
     {"head": "Honest longevity", "tag": "Non-AI", "body": "Tested hours on every product page.", "bullets": ["Lever: trust and reviews", "Risk: weak scents exposed"], "cls": "H"},
     {"head": "Scent finder", "tag": "Lead AI concept", "body": "Maps tastes or a known perfume to Bella Vita scents.", "bullets": ["Lever: conversion", "Risk: dupe-claim compliance"], "cls": "H"},
     {"head": "Signature Indian accords", "tag": "Brand", "body": "2-3 hero scents (e.g. mogra, vetiver) to own a name.", "bullets": ["Lever: organic demand", "Risk: R&D time"], "cls": "H"}])]},
 {"id": "pm-downstream", "group": "Product management", "label": "Downstream: GTM, Sales & Ops", "status": "ready",
  "intro": "How the concept reaches buyers and what operations it needs.", "blocks": [
   cards("Go-to-market", [
     {"head": "D2C + WhatsApp", "tag": "Launch", "body": "Kit offered at checkout and in WhatsApp flows (12x ROI reported).", "cls": "V"},
     {"head": "Marketplaces", "tag": "Scale", "body": "Kit as a low-ticket entry SKU on Amazon, Nykaa, Flipkart.", "cls": "H"},
     {"head": "Kiosks", "tag": "Offline", "body": "Tester strips and QR to the finder.", "cls": "H"}], cls="H"),
   cards("Operations", [
     {"head": "Vial filling", "tag": "Supply", "body": "New line for 2 ml vials.", "cls": "H"},
     {"head": "Longevity testing", "tag": "Quality", "body": "Standard skin test per scent, published.", "cls": "H"},
     {"head": "RTO control", "tag": "Logistics", "body": "Prepaid nudges on kits; RTO was ~15% (FY23).", "cls": "V"}]),
   table("Launch KPIs", [("label", "KPI"), ("target", "Target"), ("why", "Why")], [
     {"label": "Kit-to-full-size conversion", "target": "≥25%", "why": "Pays back kit cost"},
     {"label": "Return/RTO rate", "target": "−3 pts", "why": "Fewer wrong blind buys"},
     {"label": "Blended CAC", "target": "−10%", "why": "Ads are 19.7% of revenue"}], "H", SRC_WB)]},
 {"id": "pm-systems", "group": "Product management", "label": "Internal & External Products", "status": "ready",
  "intro": "Systems that would carry the concept. Vendors are not publicly confirmed.", "blocks": [
   cards("External (customer-facing)", [
     {"head": "Storefront", "tag": "D2C", "body": "Website and app with finder and kit.", "cls": "H"},
     {"head": "WhatsApp commerce", "tag": "Messaging", "body": "Reorders and kit follow-ups.", "cls": "V"}], span=1),
   cards("Internal (HRIS / CRM / ERP)", [
     {"head": "CRM", "tag": "Retention", "body": "Scent profile per customer for refills.", "cls": "H"},
     {"head": "ERP / inventory", "tag": "Ops", "body": "Vial stock and kit bundles.", "cls": "H"},
     {"head": "HRIS", "tag": "People", "body": "Fragrance R&D hiring.", "cls": "H"}], span=1)]},
 {"id": "pm-voc", "group": "Product management", "label": "Voice of Customer & Research", "status": "ready",
  "intro": "What buyers say in public reviews, and the research still to run.", "blocks": [
   text("What reviews say", "V", [("Longevity:", "top complaint in an Amazon review sample (n=30, NPS 40).", "V"),
        ("Value:", "price and gift box praised.", "V"), ("Choice:", "too many similar scents.", "H")], quote="Smells great for an hour, then it's gone.",
        source="Kimola Amazon review analysis (2025); desk research"),
   table("Research plan", [("label", "Study"), ("n", "Sample"), ("q", "Question")], [
     {"label": "Survey", "n": "400+", "q": "Is blind-buy a top-3 barrier?"},
     {"label": "Kit pilot", "n": "2,000 orders", "q": "Kit-to-full-size conversion"},
     {"label": "Longevity test", "n": "All hero scents", "q": "Hours on skin"}], "H", SRC_WB, span=1),
   cards("Open questions", [{"head": "Willingness to pay for a kit", "tag": "Pricing", "body": "₹149 vs ₹199 vs free with credit.", "cls": "H"},
     {"head": "Dupe positioning", "tag": "Legal", "body": "How far 'inspired by' can go.", "cls": "H"}], span=1)]},
 {"id": "pm-brief", "group": "Product management", "label": "Roadmap Brief & Risk", "status": "ready",
  "intro": "Draft brief for the working concept. Not a commitment until Phase 5.", "blocks": [
   cards("Now / next / later", [{"head": "Now", "tag": "0-3 months", "body": "Longevity ratings, discovery kit pilot.", "cls": "H"},
     {"head": "Next", "tag": "3-6 months", "body": "Rule-based scent finder.", "cls": "H"},
     {"head": "Later", "tag": "6-12 months", "body": "AI finder from free text, signature accords.", "cls": "H"}]),
   table("Risk register", [("label", "Risk"), ("impact", "Impact"), ("mit", "Mitigation")], [
     {"label": "Kit cannibalises full bottles", "impact": "Medium", "mit": "Credit back only on full size"},
     {"label": "Honest ratings expose weak scents", "impact": "High", "mit": "Reformulate or prune"},
     {"label": "Cash ₹4 Cr at FY25 end", "impact": "High", "mit": "Pilot small, prepaid kits"}], "H", SRC_WB),
   cards("Decision needed", [{"head": "Approve Phase 5", "tag": "Priya", "body": "Score opportunities and pick the product.", "cls": "H"}], span=1)]},
 {"id": "pm-personas", "group": "Product management", "label": "Customer Personas", "status": "ready",
  "intro": "Proto-personas from desk research. Not validated with interviews.", "blocks": [
   {"type": "personas", "span": 2, "title": "Bella Vita personas", "cls": "H", "personas": [
     {"name": "Riya Kapoor", "segment": "First perfume buyer", "age": "21", "location": "Lucknow", "occupation": "College student", "income": "₹5k/month allowance",
      "quote": "I want to smell expensive without spending ₹3,000.", "personality": ["Trend-led", "Budget-aware"], "goals": ["Signature scent under ₹600"],
      "dreams": "Compliments in class", "skill": 3, "skillLabel": "Regular", "frustrations": ["Can't smell online", "Fades fast"], "channels": ["Instagram", "Nykaa"],
      "features": ["Discovery kit", "Longevity hours"], "satisfaction": ["Lasts through the day"], "build": ["Discovery kit"], "cls": "H", "basis": "Desk research proto-persona"},
     {"name": "Arjun Mehta", "segment": "Gifter", "age": "29", "location": "Gurugram", "occupation": "Sales manager", "income": "₹12 LPA",
      "quote": "It has to look premium in the box.", "personality": ["Busy", "Generous"], "goals": ["Fast, good-looking gifts"], "dreams": "Never forget an occasion",
      "skill": 2, "skillLabel": "Moderate", "frustrations": ["Doesn't know her taste"], "channels": ["Amazon", "Blinkit"], "features": ["Gift sets", "Scent finder"],
      "satisfaction": ["Gift lands well"], "build": ["Scent finder"], "cls": "H", "basis": "Desk research proto-persona"},
     {"name": "Neha Rao", "segment": "Office wear", "age": "33", "location": "Bengaluru", "occupation": "HR lead", "income": "₹20 LPA",
      "quote": "I need it to last a 9-hour day.", "personality": ["Practical", "Loyal"], "goals": ["Long-lasting, subtle scent"], "dreams": "One reliable scent",
      "skill": 3, "skillLabel": "Regular", "frustrations": ["Reapplying at lunch"], "channels": ["Website", "WhatsApp"], "features": ["Longevity hours", "Refills"],
      "satisfaction": ["Still noticeable at 6 pm"], "build": ["Honest longevity"], "cls": "H", "basis": "Desk research proto-persona"},
     {"name": "Kabir Singh", "segment": "Dupe hunter", "age": "26", "location": "Pune", "occupation": "Software engineer", "income": "₹15 LPA",
      "quote": "Which one smells like Aventus?", "personality": ["Researcher", "Skeptical"], "goals": ["Luxury profile for less"], "dreams": "A wardrobe of scents",
      "skill": 4, "skillLabel": "Power user", "frustrations": ["Vague notes", "Fake reviews"], "channels": ["YouTube", "Reddit", "Amazon"], "features": ["Scent finder", "Notes detail"],
      "satisfaction": ["Close match, lasts"], "build": ["Scent finder"], "cls": "H", "basis": "Desk research proto-persona"}]}]}
]

here = os.path.dirname(os.path.abspath(__file__))
hdr = "// Bella Vita base dashboard data (generated by framer-src/bellavita_spec.py). V verified, C calculated, S simulated, H hypothesis, O opinion.\n// Independent case study by Priya Garg. Not affiliated with Bella Vita Organic or IDAM Natural Wellness Pvt Ltd.\n"
with open(os.path.join(here, "BellavitaData.tsx"), "w") as f:
    f.write(hdr + "export const BELLAVITA: any = " + json.dumps(DATA, ensure_ascii=False, indent=1) + "\n")
with open(os.path.join(here, "BellavitaPM.tsx"), "w") as f:
    f.write("// Product-management lifecycle tabs for Bella Vita (generated). Proto-personas and concepts are hypotheses until primary research is run.\nexport const BELLAVITA_PM: any[] = " + json.dumps(PM, ensure_ascii=False, indent=1) + "\n")
print("ok")
