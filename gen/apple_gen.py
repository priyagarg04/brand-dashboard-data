# Generates framer-src/AppleData.tsx.txt and ApplePM.tsx.txt for the Apple dashboard.
# V verified, C calculated, S simulated, H hypothesis. Independent case study, not affiliated with Apple.
import json, os
U = "7 Dec 2026"
SRC10K = "Apple 10-K FY26 and Q4 FY26 results (Oct 2026)"
SRCWB = "Apple workbook Phases 1-4 (Notion, Dec 2026): Apple 10-K FY26, IDC/Counterpoint Q3 2026, Apple India RoC FY26 via press"
WB = "https://app.notion.com/p/42fde19be18c818ea4aefc4f09a675f1"

theme = {
 "fontImport": "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap",
 "headFont": "'Inter', system-ui, sans-serif", "bodyFont": "'Inter', system-ui, sans-serif",
 "colors": {"cream": "#F5F5F7", "paper": "#FFFFFF", "sand": "#E8E8ED", "forest": "#1D1D1F", "deep": "#000000",
  "terra": "#0071E3", "terraL": "#66A8F0", "sage": "#6E6E73", "rule": "#D2D2D7", "calc": "#5A6B8C",
  "faint": "#F0F6FE", "heatRgb": "0,113,227", "side": "#1D1D1F"},
 "palette": ["#0071E3", "#1D1D1F", "#6E6E73", "#34C759", "#FF9F0A", "#66A8F0", "#AF52DE", "#D2D2D7"],
 "wordmark": {"text": "Apple", "font": "'Inter', system-ui, sans-serif", "weight": 600, "italic": False, "upper": False,
  "tracking": "-0.02em", "sideColor": "#FFFFFF", "bg": "#1D1D1F", "color": "#F5F5F7", "size": 44},
 "tagline": "Think different. (historic brand line)", "sideAccent": "#0071E3",
 "swatches": [{"name": "Space Black", "hex": "#1D1D1F"}, {"name": "White", "hex": "#FFFFFF"},
  {"name": "Light Grey", "hex": "#F5F5F7"}, {"name": "Link Blue", "hex": "#0071E3"},
  {"name": "Secondary Grey", "hex": "#6E6E73"}, {"name": "Hairline", "hex": "#D2D2D7"}],
 "type": [{"role": "Headlines", "css": "'Inter', system-ui, sans-serif", "weight": 600, "size": 32,
   "sample": "Designed to last.", "note": "Inter is a free stand-in for Apple's proprietary SF Pro."},
  {"role": "Body", "css": "'Inter', system-ui, sans-serif", "weight": 400, "size": 16,
   "sample": "Pay monthly. Trade in. Upgrade.", "note": "Same family for UI text."}],
 "identity": ["Logo: the bitten-apple mark; not reproduced here.",
  "Colour: black, white and light grey with blue for links and actions.",
  "Voice: short, confident, benefit-first.",
  "Hex values are approximations from Apple's public website, not official specifications."]}

def kp(label, value, cls="V", note=None, tone=None, source=SRC10K):
    d = {"label": label, "cls": cls, "value": value, "source": source}
    if note: d["note"] = note
    if tone: d["tone"] = tone
    return d

def it(head, body, cls="V"): return {"head": head, "body": body, "cls": cls}

tabs = []
tabs.append({"id": "overview", "label": "Executive Overview", "status": "ready",
 "intro": "Apple had a record FY26: net sales of $478.8B (+15%) and net income of $132.2B, carried by the iPhone 18 cycle, Greater China and Services. In India it is a fast-growing premium player: Apple India revenue crossed ₹1 lakh crore in FY26 (April-March). This dashboard covers Phases 1-4 (company, market, competitors, customers). No product is proposed until Phase 5 is approved.",
 "blocks": [
  {"type": "brandkit", "span": 2, "title": "Brand kit", "sub": "Colours and type approximated from public brand touchpoints", "cls": "C", "source": "apple.com (Dec 2026)", "updated": U},
  {"type": "kpis", "span": 2, "items": [
    kp("Net sales FY26", "$478.8B", note="+15% YoY", tone="good"),
    kp("Net income FY26", "$132.2B", note="Net margin 27.6% (calculated)", tone="good"),
    kp("Services revenue FY26", "$123.3B", note="25.7% of sales; ~76% gross margin (Q4)"),
    kp("Active installed base", "2.5B+ devices", note="1.5B+ paid subscriptions"),
    kp("Apple India revenue FY26", "₹1,03,853 Cr", note="+31% (Apr-Mar)", tone="good", source="Apple India RoC filing FY26, via Indian business press (Nov 2026)"),
    kp("India smartphone unit share", "10.1%", note="#4, Q3 2026; units -25%", tone="bad", source="IDC India Q3 2026 tracker (Nov 2026)")]},
  {"type": "text", "title": "Key findings (Phases 1-4)", "cls": "V",
   "quote": "I want an iPhone, but I can't tell which model, and which way of paying for it, gives me the best value over the years I'll own it.",
   "items": [it("Services is the profit engine:", "26% of revenue but an estimated ~40% of gross profit, at ~76% gross margin vs ~37% for products.", "C"),
    it("India is a value play:", "10.1% of units but ~28% of value (CY2025); premium phones are 22% of shipments.", "C"),
    it("India buys on credit:", "42% of smartphone sales are financed; Apple loans average 17.2 months vs 11.4 for Samsung.", "C"),
    it("AI is not the moat:", "Siri in iOS 27 is built on Google's Gemini; ACSI 2026 has Apple at 80 vs Samsung 81.", "V"),
    it("Regulation is the risk:", "Google search deal limited to one-year non-exclusive terms; India CCI case worst case up to $38B (Apple's own filing).", "V")],
   "source": SRCWB, "updated": U},
  {"type": "text", "title": "Scope and data notes", "cls": "C",
   "items": [it("Fiscal years:", "Apple's FY ends late September; Apple India reports April-March. The two are never added.", "C"),
    it("FX:", "₹88/$ for conversions.", "C"),
    it("Primary research:", "not run yet. Personas and pain scores are hypotheses from desk research.", "H"),
    it("Full data register:", "67 rows with source and date in the Notion workbook.", "V")],
   "source": WB, "updated": U}]})

tabs.append({"id": "financials", "label": "Company & Financials", "status": "ready",
 "intro": "Where Apple's money comes from: iPhone is the cash cow, Services the star. FY26 growth came from iPhone (+21%) and Mac; iPad and Wearables shrank in Q4. Margins are under pressure from memory costs (Dec-quarter gross margin guide 45-46%).",
 "blocks": [
  {"type": "xy", "span": 2, "kind": "column", "title": "Revenue by segment, FY25 vs FY26", "cls": "V", "unit": "$B",
   "labels": ["iPhone", "Services", "Mac + iPad + Wearables"],
   "series": [{"name": "FY25", "values": [209.6, 109.2, 97.4]}, {"name": "FY26", "values": [254.1, 123.3, 101.4]}],
   "source": SRC10K + "; Mac+iPad+Wearables is the calculated residual", "updated": U},
  {"type": "bars", "title": "Q4 FY26 revenue by product", "cls": "V", "unit": "$B", "prefix": "$",
   "rows": [{"label": "iPhone", "value": 57.6, "highlight": True}, {"label": "Services", "value": 31.6}, {"label": "Mac", "value": 10.8}, {"label": "Wearables, Home & Acc.", "value": 8.3}, {"label": "iPad", "value": 6.2}],
   "source": "Apple Q4 FY26 results (Oct 2026)", "updated": U},
  {"type": "bars", "title": "Q4 FY26 growth by product", "cls": "V", "unit": "%",
   "rows": [{"label": "Mac", "value": 24}, {"label": "iPhone", "value": 17, "highlight": True}, {"label": "Services", "value": 10}, {"label": "Wearables", "value": -8}, {"label": "iPad", "value": -10}],
   "source": "Apple Q4 FY26 results (Oct 2026)", "updated": U},
  {"type": "bars", "title": "Gross margin, Q4 FY26", "cls": "V", "unit": "%",
   "rows": [{"label": "Services", "value": 76, "highlight": True}, {"label": "Total", "value": 47.9}, {"label": "Products", "value": 37.2}],
   "source": "Apple Q4 FY26 results (Oct 2026)", "updated": U},
  {"type": "kpis", "items": [kp("Operating cash flow FY26", "$145.1B"), kp("Buybacks FY26", "$85.8B"), kp("Cash and equivalents", "$136.9B"),
    kp("Employees", "~167,000"), kp("Indirect channel share", "~60% of sales"), kp("Dec-quarter guide", "+7-10% revenue", note="Gross margin 45-46%", tone="bad", source="Apple Q4 FY26 call (Oct 2026)")]},
  {"type": "swot", "span": 2, "title": "SWOT", "cls": "H",
   "s": ["Brand and ecosystem lock-in", "Own silicon", "$145B operating cash flow", "2.5B+ installed base"],
   "w": ["AI model dependence (Gemini)", "iPad and Wearables declining", "Thin service network in Tier-2 India"],
   "o": ["India premiumisation and financing", "Services in emerging markets", "Foldables (Duo)"],
   "t": ["App Store and Google-default regulation (EU, US, India)", "Memory cost inflation", "China competition (Huawei)"],
   "source": SRCWB, "updated": U}]})

tabs.append({"id": "market", "label": "Market Intelligence", "status": "ready",
 "intro": "The smartphone market is shrinking in units but growing in value: Q3 2026 shipments fell 22% while revenue rose 3% and ASP rose 27%, as memory costs push prices up. Apple takes about half of industry revenue on about a fifth of units.",
 "blocks": [
  {"type": "bars", "title": "Global smartphone unit share, Q3 2026", "cls": "V", "unit": "%",
   "rows": [{"label": "Samsung", "value": 22.6}, {"label": "Apple", "value": 22.4, "highlight": True}, {"label": "Xiaomi", "value": 12.0}, {"label": "OPPO", "value": 10.0}, {"label": "vivo", "value": 7.5}, {"label": "Others", "value": 25.5}],
   "source": "IDC Worldwide Quarterly Mobile Phone Tracker, Q3 2026 (Oct 2026); Others calculated", "updated": U},
  {"type": "bars", "title": "Share of global smartphone revenue, Q3 2026", "cls": "C", "unit": "%",
   "rows": [{"label": "Apple", "value": 50, "highlight": True}, {"label": "Samsung", "value": 19}, {"label": "All others", "value": 31}],
   "source": "Counterpoint Research global smartphone revenue tracker Q3 2026; all others calculated", "updated": U},
  {"type": "kpis", "span": 2, "items": [
    kp("Global shipments Q3 2026", "255.3M", note="-22% YoY", tone="bad", source="IDC Q3 2026"),
    kp("Global revenue Q3 2026", "$114B", cls="C", note="+3% YoY", source="Counterpoint Q3 2026"),
    kp("Global ASP", "$442", cls="C", note="+27% YoY", source="Counterpoint Q3 2026"),
    kp("Memory cost change", "+350%", cls="C", note="2026, drives price rises", tone="bad", source="Counterpoint (2026)"),
    kp("TAM: global smartphone revenue", "~$456B/yr", cls="C", note="Q3 run-rate x 4", source="Calculated from Counterpoint"),
    kp("SAM: India smartphone market", "~$55B/yr", cls="C", note="Shipments x ASP run-rate", source="Calculated from IDC/Counterpoint")]},
  {"type": "text", "span": 2, "title": "Market implications", "cls": "H",
   "items": [it("Value over volume:", "rising prices favour the brand with pricing power, but stretch first-time buyers in emerging markets.", "H"),
    it("Financing is the market:", "in India 42% of sales are financed; the buying decision is a monthly number, not a sticker price.", "C"),
    it("AI as an upgrade trigger:", "unproven; satisfaction scores for AI features are high (85) but switching data is not public.", "H")],
   "source": SRCWB, "updated": U}]})

tabs.append({"id": "competitors", "label": "Competitor & Digital", "status": "ready",
 "intro": "Apple's rivals win on price ladders and local features, not on brand. Samsung matches Apple on satisfaction and leads on units; Chinese brands own India's volume; Google leads in AI models that Apple now licenses.",
 "blocks": [
  {"type": "table", "span": 2, "title": "Competitor benchmark", "cls": "C", "search": False,
   "cols": [{"key": "label", "label": "Brand"}, {"key": "share", "label": "Global unit share Q3 2026"}, {"key": "pos", "label": "Positioning"}, {"key": "india", "label": "India angle"}, {"key": "threat", "label": "Threat to Apple"}],
   "rows": [{"label": "Samsung", "share": "22.6% (V)", "pos": "Full ladder, foldables, Galaxy AI", "india": "Strong offline + EMI, shorter loans (11.4 mo)", "threat": "High"},
    {"label": "Xiaomi", "share": "12.0% (V)", "pos": "Value to premium", "india": "Volume leader, pushing up-market", "threat": "Medium"},
    {"label": "OPPO / OnePlus", "share": "10.0% (V, OPPO)", "pos": "Camera, fast charging", "india": "OnePlus as premium-lite", "threat": "Medium"},
    {"label": "vivo", "share": "7.5% (V)", "pos": "Camera, offline retail", "india": "Deep Tier-2/3 distribution", "threat": "Medium"},
    {"label": "Google Pixel", "share": "n/a", "pos": "AI-first Android", "india": "Small, growing", "threat": "Medium (AI narrative)"},
    {"label": "Huawei", "share": "n/a", "pos": "Premium, China", "india": "Not present", "threat": "High in China"}],
   "source": "IDC Q3 2026; Counterpoint India Q3 2026; analyst assessment for positioning", "updated": U},
  {"type": "bars", "title": "Average loan tenure on phone purchases, India", "cls": "C", "unit": " months",
   "rows": [{"label": "Apple", "value": 17.2, "highlight": True}, {"label": "Samsung", "value": 11.4}],
   "source": "Counterpoint India financing study (2026)", "updated": U},
  {"type": "bars", "title": "Customer satisfaction, ACSI 2026", "cls": "V", "unit": "",
   "rows": [{"label": "Samsung", "value": 81}, {"label": "Apple", "value": 80, "highlight": True}],
   "source": "ACSI Telecommunications & Cell Phone Study 2026", "updated": U},
  {"type": "text", "span": 2, "title": "Digital and AI position", "cls": "V",
   "items": [it("Siri:", "2.5B+ requests a day; rebuilt on Google's Gemini in iOS 27.", "V"),
    it("Defaults:", "Google pays Apple to be Safari's default search; US remedy limits this to one-year non-exclusive deals.", "V"),
    it("White space:", "Indian-language AI and transparent total-cost-of-ownership tools are not owned by any brand.", "H"),
    it("Not measured:", "social follower counts and web traffic were not refreshed in this pass; marked planned.", "C")],
   "source": SRCWB, "updated": U}]})

tabs.append({"id": "customers", "label": "Customer Discovery", "status": "ready",
 "intro": "Desk-research customer discovery for India. Pain scores are analyst hypotheses (1-5) built from reviews, press and financing data, not survey results. The top pain is mostly a transparency problem, so conventional software comes before AI.",
 "blocks": [
  {"type": "bars", "span": 2, "title": "Pain-point severity (hypothesis, 1-5)", "cls": "H", "unit": "",
   "rows": [{"label": "Can't judge value over the ownership period", "value": 4.3, "highlight": True}, {"label": "Price rises from memory costs", "value": 4.0}, {"label": "Is the AI worth paying more for?", "value": 3.9}, {"label": "Service quality in Tier-2 cities", "value": 3.8}, {"label": "Indian-language AI", "value": 3.6}, {"label": "Switching from Android", "value": 3.2}],
   "source": SRCWB, "updated": U},
  {"type": "kpis", "items": [
    kp("Sales financed (India)", "42%", cls="C", source="Counterpoint India (2026)"),
    kp("Tier-2 EMI penetration", "57.5%", cls="C", source="Counterpoint India (2026)"),
    kp("18 Pro monthly on avg Apple EMI", "~₹9,600", cls="C", note="₹1,64,900 / 17.2 months, before interest", source="Calculated"),
    kp("Premium share of India shipments", "22%", cls="C", source="Counterpoint India (2026)")]},
  {"type": "text", "title": "Jobs to be done", "cls": "H",
   "quote": "Help me buy the right iPhone at a monthly cost I can carry, and feel sure it's still worth it in three years.",
   "items": [it("Functional:", "choose a model and payment plan; get service when something breaks.", "H"),
    it("Emotional:", "feel smart about a big purchase, not stretched.", "H"),
    it("Social:", "own the brand that signals success.", "H"),
    it("AI gate:", "most of this needs clear numbers, not AI. AI only helps explain 'is this feature worth it for me'.", "H")],
   "source": SRCWB, "updated": U},
  {"type": "funnel", "title": "India first-iPhone journey (illustrative)", "cls": "S",
   "steps": [{"label": "Considers iPhone", "value": 100}, {"label": "Compares models + EMIs", "value": 62}, {"label": "Visits store / app", "value": 38}, {"label": "Buys", "value": 21}, {"label": "Adds 2nd Apple device in year 1", "value": 7}],
   "source": "Simulated to illustrate drop-off; not Apple data", "updated": U}]})

tabs.append({"id": "india", "label": "India Deep Dive", "status": "ready",
 "intro": "Apple India crossed ₹1 lakh crore in revenue in FY26 (April-March), up 31%, with profit up 66%. But Apple's unit share in Q3 2026 was 10.1% and units fell 25% as the market fell 23%. Growth is value-led and financing-led.",
 "blocks": [
  {"type": "xy", "kind": "column", "title": "Apple India revenue (₹ Cr)", "cls": "C", "unit": "₹ Cr",
   "labels": ["FY25", "FY26"], "series": [{"name": "Revenue", "values": [79277, 103853]}],
   "source": "FY26 from Apple India RoC filing via press (V); FY25 back-calculated from +31% (C)", "updated": U},
  {"type": "xy", "kind": "column", "title": "Apple India net profit (₹ Cr)", "cls": "C", "unit": "₹ Cr",
   "labels": ["FY25", "FY26"], "series": [{"name": "Net profit", "values": [3199, 5311]}],
   "source": "FY26 from Apple India RoC filing via press (V); FY25 back-calculated from +66% (C)", "updated": U},
  {"type": "kpis", "span": 2, "items": [
    kp("iPhones sold in India FY26", "~14M", note="+24%", tone="good", source="Industry estimates via press (Nov 2026)"),
    kp("Apple India net margin", "5.1%", cls="C", note="Distribution margin, not global margin", source="Calculated"),
    kp("Apple Stores in India", "7", note="Kukatpally, Hyderabad opens 10 Dec 2026", source="Apple Newsroom / press (Dec 2026)"),
    kp("India Q3 2026 market", "36.8M units", note="-23.3% YoY", tone="bad", source="IDC India Q3 2026"),
    kp("India smartphone ASP", "$371", cls="C", source="Counterpoint India Q3 2026"),
    kp("Apple value share (CY2025)", "~28%", cls="C", source="Counterpoint India CY2025")]},
  {"type": "table", "span": 2, "title": "iPhone 18 family India prices", "cls": "V", "search": False,
   "cols": [{"key": "label", "label": "Model"}, {"key": "price", "label": "Launch price"}, {"key": "emi", "label": "Monthly at 17.2-month avg tenure (C)"}],
   "rows": [{"label": "iPhone 18 Pro", "price": "₹1,64,900", "emi": "~₹9,600"}, {"label": "iPhone 18 Pro Max", "price": "₹1,79,900", "emi": "~₹10,500"}, {"label": "iPhone Duo (foldable)", "price": "₹2,99,900", "emi": "~₹17,400"}],
   "source": "apple.com/in (Sep 2026); EMI is a simple division, before interest and offers", "updated": U},
  {"type": "text", "span": 2, "title": "Regulatory watch (India)", "cls": "V",
   "items": [it("CCI case:", "investigation into App Store practices; penalty rules allow global-turnover fines; Apple's own worst-case estimate is up to $38B. No final order found as of Dec 2026.", "V"),
    it("Make in India:", "iPhone assembly by Foxconn and Tata Electronics under PLI supports exports and local pricing.", "V")],
   "source": "Delhi High Court filings and press coverage (2026)", "updated": U}]})

tabs.append({"id": "autopsy", "label": "Brand Autopsy", "status": "ready",
 "intro": "Analyst verdict: 8.4/10. The widest consumer moat in the world, now run as a toll road that regulators are chipping at. Full 22-section autopsy in the Notion workbook. Hot takes are opinions, backed by numbers elsewhere in this dashboard.",
 "blocks": [
  {"type": "kpis", "span": 2, "items": [kp("Overall score", "8.4/10", cls="O", source="Analyst scorecard"), kp("Moat", "Wide 5/5", cls="O", source="Analyst scorecard"), kp("Brand equity (CBBE)", "9.2/10", cls="O", source="Analyst scorecard"), kp("UAmore relevance", "★★★★", cls="O", source="Analyst scorecard")]},
  {"type": "text", "span": 2, "title": "Hot takes", "cls": "O",
   "items": [it("HT111:", "Apple doesn't sell iPhones in India. Banks do. 42% of Indian smartphones are bought on credit, and the average Apple loan runs 17.2 months.", "O"),
    it("HT112:", "Apple has 10% of India's smartphones and over a quarter of the money. It doesn't need more Indians to buy iPhones; it needs the ones who do to buy a Watch.", "O"),
    it("HT113:", "The world's most valuable privacy brand runs its assistant on Google's model and earns billions from Google's defaults. 'Privacy. That's iPhone.' has a landlord.", "O"),
    it("HT114:", "Apple's biggest competitor isn't Samsung. It's the regulator.", "O"),
    it("HT115:", "Seven stores built Apple's brand in India. Hundreds of third-party service centres will decide whether it keeps it.", "O")],
   "source": "Apple — Brand Autopsy (Notion, Dec 2026)", "updated": U}]})

data = {"name": "Apple", "focus": "Consumer devices, services and the iPhone ecosystem (global, India lens)", "accent": "#0071E3",
 "liveSlug": "apple", "theme": theme, "asOf": U,
 "entities": ["Apple", "Samsung", "Xiaomi", "OPPO / OnePlus", "vivo", "Google Pixel", "Huawei"],
 "disclosure": "Independent case study by Priya Garg. Not affiliated with, endorsed by or based on confidential information from Apple Inc. Figures marked Verified come from public sources named under each chart. No AI backend is connected to this dashboard; nothing here is AI-generated at runtime.",
 "tabs": tabs}

# ---------------- PM tabs ----------------
LEAD = "Upgrade Clarity"
def stage(name, status, what, fields): return {"name": name, "status": status, "what": what, "cls": "H", "fields": [{"k": k, "v": v} for k, v in fields]}
pm = []
pm.append({"id": "pm-lifecycle", "group": "Product management", "label": "Product Lifecycle", "status": "ready",
 "intro": f"End-to-end lifecycle for a provisional lead concept, {LEAD} (hypothesis, pending Phase 5 approval): conceive, plan, develop, test, launch, deliver, retire. Then where each Apple product line sits on the product life cycle.",
 "blocks": [
  {"type": "stages", "span": 2, "title": f"Lifecycle plan: {LEAD} (provisional)", "sub": "Click a stage for activities, exit gate and metrics", "cls": "H", "stages": [
   stage("Conceive", "now", "Problem: “I can't tell which iPhone, and which way of paying, gives me the best value over the years I'll own it, or whether the AI is worth more.” Concept: one monthly 'cost to own' for each model: EMI, trade-in credit, AppleCare and expected resale, side by side. Deterministic numbers; an LLM only explains features in plain language.",
     [("Inputs", ["Phases 1-4 desk research (done)", "42% of India sales financed", "Apple EMI 17.2 months"]), ("Concept", "Total-cost-of-ownership comparison in the Apple Store app and at resellers"), ("Exit gate", "Survey: 'unsure about value over ownership' is a top-3 purchase barrier (n≥400)")]),
   stage("Plan", "next", "Size the opportunity, check portfolio fit, write the PRD.",
     [("Sizing", "~14M iPhones a year in India (FY26 est.); 1 pt better conversion ≈ 140k phones (calculated)"), ("Portfolio fit", "Supports iPhone, Trade In, AppleCare and Apple One"), ("Artefacts", ["PRD", "Roadmap", "Metric tree"]), ("Exit gate", "Business case approved")]),
   stage("Develop", "next", "Build the MVP with the conventional parts first.",
     [("MVP scope", ["Model compare with monthly cost", "Trade-in estimate", "Resale curve by model"]), ("Not in MVP", ["Chat assistant", "Credit underwriting"]), ("Exit gate", "Numbers match bank and trade-in quotes within ±2%")]),
   stage("Test", "later", "Usability and A/B tests.",
     [("Tests", ["Usability n=8", "A/B in 2 cities"]), ("Success", "Conversion +1 pt; regret survey down"), ("Exit gate", "No misleading-pricing issues found")]),
   stage("Launch", "later", "Staged launch.",
     [("Plan", "Apple Store app India, then authorised resellers"), ("Marketing", "'Know your real monthly cost'"), ("Exit gate", "Support load within plan")]),
   stage("Deliver", "later", "Operate and grow.",
     [("Operate", "Daily price and offer feed checks"), ("Grow", "Add Mac and iPad"), ("Metrics", ["Conversion", "Attach rate of AppleCare", "Trade-in share"])]),
   stage("Retire", "later", "Retire features that don't earn their place.",
     [("Candidates", ["Static comparison PDFs"]), ("Criteria", "Usage under 2% of sessions for 2 quarters"), ("Exit plan", "Redirect to the live comparison")])]},
  {"type": "plc", "span": 2, "title": "Apple portfolio on the product life cycle", "sub": "Placement is analyst judgement from reported growth", "cls": "C", "items": [
    {"name": "Services", "short": "Services", "stage": "Growth", "note": "+12.9% FY26, ~76% GM", "move": "De-risk from commissions", "cls": "V"},
    {"name": "iPhone", "short": "iPhone", "stage": "Maturity", "t": 0.3, "note": "+21% FY26 on upgrade cycle", "move": "Price ladder + financing", "cls": "V"},
    {"name": "Mac", "short": "Mac", "stage": "Maturity", "t": 0.2, "note": "+24% Q4 FY26", "move": "Ride Apple silicon", "cls": "V"},
    {"name": "Foldable iPhone Duo", "short": "Duo", "stage": "Introduction", "note": "₹2,99,900 in India", "move": "Prove demand", "cls": "V"},
    {"name": "Vision Pro", "short": "Vision", "stage": "Introduction", "t": 0.6, "note": "Niche", "move": "Hold, cut cost", "cls": "H"},
    {"name": "iPad", "short": "iPad", "stage": "Maturity", "t": 0.8, "note": "-10% Q4 FY26", "move": "Simplify line-up", "cls": "V"},
    {"name": "Wearables", "short": "Wear", "stage": "Decline", "t": 0.15, "note": "-8% Q4 FY26", "move": "Health features to restart", "cls": "C"}],
   "source": SRCWB, "updated": U}]})

pm.append({"id": "pm-upstream", "group": "Product management", "label": "Portfolio & Upstream Strategy", "status": "ready",
 "intro": "Upstream product management: vision, portfolio fit, new concepts aimed at profit, and what to build and not build. All concepts are hypotheses until Phase 5.",
 "blocks": [
  {"type": "text", "title": "Vision and value alignment", "cls": "V", "quote": "Apple's stated aim: to bring the best user experience to customers through innovative hardware, software and services.",
   "items": [it("Ecosystem first:", "every concept should make the next Apple device or service more likely.", "H"), it("Privacy:", "no concept may depend on selling user data.", "V"), it("Test:", "does it make owning Apple clearer or easier?", "H")],
   "source": "Apple 10-K FY26 business description", "updated": U},
  {"type": "table", "title": "Portfolio map and fit", "cls": "C", "search": False,
   "cols": [{"key": "label", "label": "Line"}, {"key": "role", "label": "Role"}, {"key": "signal", "label": "Latest signal"}, {"key": "fit", "label": "Fit"}],
   "rows": [{"label": "iPhone", "role": "Cash cow", "signal": "+21% FY26", "fit": "Core"}, {"label": "Services", "role": "Profit engine", "signal": "+12.9%", "fit": "Core"}, {"label": "Mac", "role": "Growth", "signal": "+24% Q4", "fit": "High"}, {"label": "iPad", "role": "Mature", "signal": "-10% Q4", "fit": "Medium"}, {"label": "Wearables", "role": "Attach", "signal": "-8% Q4", "fit": "High"}],
   "source": SRC10K, "updated": U},
  {"type": "cards", "span": 2, "title": "New product concepts (hypotheses)", "cls": "H", "cards": [
    {"head": LEAD, "tag": "Lead concept · conversion", "body": "Monthly cost-to-own comparison: EMI, trade-in, AppleCare, resale.", "bullets": ["Lever: conversion and AppleCare attach", "Evidence: 42% financed, 17.2-month loans", "Risk: exposes high prices"], "cls": "H"},
    {"head": "Tier-2 service promise", "tag": "Retention", "body": "Certified doorstep pickup and repair standards outside metros.", "bullets": ["Lever: loyalty at upgrade", "Risk: partner cost"], "cls": "H"},
    {"head": "Indian-language Siri explanations", "tag": "AI", "body": "Explain features and settings in Hindi and regional languages.", "bullets": ["Lever: AI credibility", "Risk: quality"], "cls": "H"},
    {"head": "Second-device bundles", "tag": "Attach", "body": "iPhone + AirPods/Watch on one EMI.", "bullets": ["Lever: ecosystem attach", "Risk: margin"], "cls": "H"}],
   "source": SRCWB, "updated": U},
  {"type": "cards", "span": 2, "title": "Strategic decisions: what to build and what not to", "cls": "H", "cards": [
    {"head": f"Build: {LEAD}", "tag": "Build now", "status": "now", "body": "Conventional software; LLM only explains.", "cls": "H"},
    {"head": "Build next: Tier-2 service", "tag": "Next", "status": "next", "body": "Protects the most stretched buyers.", "cls": "H"},
    {"head": "Don't build: generic shopping chatbot", "tag": "Do not build", "status": "later", "body": "Commodity; Gemini and marketplaces already do it.", "cls": "C"},
    {"head": "AI decision gate", "tag": "Where AI helps", "status": "later", "body": "Explanations and language; prices and trade-in values are deterministic.", "cls": "H"}],
   "source": SRCWB, "updated": U}]})

pm.append({"id": "pm-downstream", "group": "Product management", "label": "Downstream: GTM, Sales & Ops", "status": "ready",
 "intro": "After development: marketing, channels, delivery, post-launch operations, and playbooks for each life-cycle phase.",
 "blocks": [
  {"type": "cards", "span": 2, "title": "Go-to-market, sales and delivery", "cls": "H", "cards": [
    {"head": "Positioning", "body": "'Know your real monthly cost before you buy.'", "cls": "H"},
    {"head": "Marketing", "bullets": ["Launch-season in-app cards", "Creator explainers", "Store staff training"], "cls": "H"},
    {"head": "Sales channels", "bullets": ["Apple Store app and online", "7 Apple Stores", "Authorised resellers", "Marketplaces via embed"], "cls": "H"},
    {"head": "Pricing", "body": "Free; monetised through conversion and AppleCare attach.", "cls": "H"},
    {"head": "Post-launch operations", "bullets": ["Offer-feed accuracy", "Complaint audits", "Resale curve refresh"], "cls": "H"}],
   "source": SRCWB, "updated": U},
  {"type": "cards", "span": 2, "title": "Life-cycle playbooks", "cls": "H", "cards": [
    {"head": "Growth", "tag": "Services, Mac", "status": "now", "bullets": ["Subscriptions not tied to commissions", "Education pricing"], "cls": "H"},
    {"head": "Maturity", "tag": "iPhone, iPad", "status": "next", "bullets": ["Price ladder", "Financing", "Trade-in"], "cls": "H"},
    {"head": "Decline", "tag": "Wearables (if trend holds)", "status": "later", "bullets": ["Health features", "Simplify line-up"], "cls": "H"}],
   "source": SRCWB, "updated": U},
  {"type": "table", "span": 2, "title": "Post-launch operating rhythm", "cls": "H", "search": False,
   "cols": [{"key": "label", "label": "Cadence"}, {"key": "what", "label": "What is reviewed"}, {"key": "who", "label": "Who"}, {"key": "out", "label": "Output"}],
   "rows": [{"label": "Daily", "what": "Offer and price feed accuracy", "who": "PM + ops", "out": "Fixes"}, {"label": "Weekly", "what": "Conversion vs holdout", "who": "Squad", "out": "Experiments"}, {"label": "Monthly", "what": "Competitor EMI and trade-in offers", "who": "Product lead", "out": "Roadmap"}, {"label": "Quarterly", "what": "Attach rates, retire list", "who": "Leadership", "out": "Invest / hold / retire"}],
   "source": "Proposed operating model (analyst)", "updated": U}]})

pm.append({"id": "pm-systems", "group": "Product management", "label": "Internal & External Products", "status": "ready",
 "intro": "Product management covers internal tools (HRIS, CRM, ERP) as well as products sold to customers. Internal-system notes are hypotheses; Apple doesn't disclose its internal stack.",
 "blocks": [
  {"type": "cards", "span": 2, "title": "Internal products: HRIS, CRM, ERP", "cls": "H", "cards": [
    {"head": "HRIS", "tag": "~167k employees", "body": "Retail staff scheduling and training at scale.", "bullets": ["Opportunity: store-staff training on financing explanations", "Measure: time to competency"], "cls": "H"},
    {"head": "CRM", "tag": "Customers + resellers", "body": "Reseller and service-partner quality scores.", "bullets": ["Opportunity: Tier-2 service score", "Measure: repeat repairs"], "cls": "H"},
    {"head": "ERP and supply chain", "tag": "India assembly", "body": "Memory cost shocks and PLI exports.", "bullets": ["Opportunity: cost-pass-through scenarios", "Measure: gross margin variance"], "cls": "H"}],
   "source": "Analyst hypotheses", "updated": U},
  {"type": "cards", "span": 2, "title": "External products: goods and services", "cls": "V", "cards": [
    {"head": "Tangible goods", "tag": "Hardware", "bullets": ["iPhone", "Mac", "iPad", "Wearables, Home & Accessories"], "cls": "V"},
    {"head": "Digital services", "tag": "Services", "bullets": ["App Store", "iCloud+", "Apple Music, TV+, Arcade", "Apple Pay", "AppleCare"], "cls": "V"}],
   "source": SRC10K, "updated": U}]})

pm.append({"id": "pm-voc", "group": "Product management", "label": "Voice of Customer & Research", "status": "ready",
 "intro": "What customers say (desk research), where needs are unmet, and the primary research plan. Survey and interviews have not been run.",
 "blocks": [
  {"type": "text", "title": "What customers are telling us (desk research)", "cls": "C", "quote": "I love the phone. I just don't know if this year's one is worth ₹1.6 lakh.",
   "items": [it("Financing:", "42% of sales financed; Apple loans 17.2 months.", "C"), it("Satisfaction:", "ACSI 80 vs Samsung 81.", "V"), it("AI:", "AI features rated 85, but Siri delays drew criticism.", "V"), it("Service:", "uneven outside metros (reviews and press).", "H")],
   "source": SRCWB, "updated": U},
  {"type": "table", "span": 2, "title": "Customer needs vs market availability", "cls": "H", "search": False,
   "cols": [{"key": "label", "label": "Customer need"}, {"key": "today", "label": "Who serves it today"}, {"key": "gap", "label": "Gap"}, {"key": "opp", "label": "Product response"}],
   "rows": [{"label": "Know the real monthly cost", "today": "Banks, marketplaces", "gap": "Scattered, no resale view", "opp": LEAD}, {"label": "Is the AI worth it for me?", "today": "Reviews, ads", "gap": "No personal answer", "opp": "Plain-language explainer"}, {"label": "Reliable repair nearby", "today": "Third-party centres", "gap": "Uneven quality", "opp": "Tier-2 service promise"}, {"label": "Use AI in my language", "today": "Google, local apps", "gap": "Limited on iPhone", "opp": "Indian-language explanations"}],
   "source": SRCWB, "updated": U},
  {"type": "cards", "span": 2, "title": "Primary research plan", "sub": "Ready to run; results will replace hypotheses", "cls": "H", "cards": [
    {"head": "Survey", "tag": "n ≥ 400", "body": "Indian smartphone buyers planning a purchase in 6 months.", "cls": "H"},
    {"head": "Interviews", "tag": "12", "body": "First-time iPhone buyers on EMI; Android switchers.", "cls": "H"},
    {"head": "Store observation", "tag": "2 stores", "body": "How financing is explained.", "cls": "H"},
    {"head": "Review mining", "tag": "Public", "body": "App Store, X, Reddit India.", "cls": "C"}],
   "source": "Research plan (analyst)", "updated": U}]})

pm.append({"id": "pm-brief", "group": "Product management", "label": "Roadmap Brief & Risk", "status": "ready",
 "intro": f"One-page brief for the provisional concept {LEAD}, the risk register and competitor signals.",
 "blocks": [
  {"type": "cards", "span": 2, "title": f"Product brief: {LEAD} (provisional)", "cls": "H", "cards": [
    {"head": "What it is", "body": "Monthly cost-to-own comparison across iPhone models and payment options.", "cls": "H"},
    {"head": "Why it matters", "body": "In India the purchase decision is a monthly number.", "cls": "H"},
    {"head": "For whom", "body": "First-time and upgrading buyers: Rohan, Meera, Arjun.", "cls": "H"},
    {"head": "How it launches", "body": "Apple Store app India, then resellers.", "cls": "H"},
    {"head": "When", "body": "Research Q1 2027, MVP Q2, test Q3, launch before the iPhone 19 cycle (proposed).", "cls": "H"},
    {"head": "Improvements needed", "body": "Bank offer feeds, resale data, trade-in API.", "cls": "H"}],
   "source": SRCWB, "updated": U},
  {"type": "table", "span": 2, "title": "Risk register", "cls": "H", "search": False,
   "cols": [{"key": "label", "label": "Risk"}, {"key": "l", "label": "Likelihood"}, {"key": "i", "label": "Impact"}, {"key": "m", "label": "Mitigation"}],
   "rows": [{"label": "Transparency highlights high prices", "l": "Medium", "i": "Medium", "m": "Lead with resale and longevity"}, {"label": "Offer data goes stale", "l": "High", "i": "High", "m": "Daily feed checks"}, {"label": "Lending-regulation scrutiny (RBI)", "l": "Medium", "i": "Medium", "m": "Show partner terms, not Apple credit"}, {"label": "Regulatory fines (CCI)", "l": "Medium", "i": "High", "m": "Outside product scope; monitor"}],
   "source": "Analyst assessment", "updated": U},
  {"type": "cards", "span": 2, "title": "Competition monitoring", "cls": "C", "cards": [
    {"head": "Samsung", "tag": "Monthly", "body": "EMI offers, Galaxy AI, foldable prices.", "cls": "C"},
    {"head": "Google Pixel", "tag": "Quarterly", "body": "AI features in India.", "cls": "C"},
    {"head": "Xiaomi / vivo / OnePlus", "tag": "Quarterly", "body": "Premium push.", "cls": "C"},
    {"head": "Marketplaces", "tag": "Sale events", "body": "Bank offers on iPhone.", "cls": "C"}],
   "source": SRCWB, "updated": U}]})

def persona(name, segment, age, loc, occ, inc, quote, pers, goals, dreams, skill, sl, fr, ch, feat, sat, build):
    return {"name": name, "segment": segment, "age": age, "location": loc, "occupation": occ, "income": inc, "quote": quote,
     "personality": pers, "goals": goals, "dreams": dreams, "skill": skill, "skillLabel": sl, "frustrations": fr, "channels": ch,
     "features": feat, "satisfaction": sat, "build": build, "cls": "H", "basis": "Desk research proto-persona"}
pm.append({"id": "pm-personas", "group": "Product management", "label": "Customer Personas", "status": "ready",
 "intro": "Proto-personas from desk research (financing data, reviews, press). Hypotheses until interviews are run.",
 "blocks": [{"type": "personas", "span": 2, "title": "Apple India personas", "cls": "H", "personas": [
   persona("Rohan Mehta", "First iPhone, on EMI", "26", "Bengaluru", "Software engineer", "₹18 LPA", "I can afford ₹8,000 a month. I can't tell which model that really buys me.", ["Ambitious", "Research-heavy", "Status-aware"], ["Right model, no regret"], "Own the full Apple setup", 4, "Confident", ["Confusing EMI offers", "Unclear resale"], ["YouTube reviews", "Amazon", "Instagram"], ["Monthly cost compare", "Trade-in value"], ["No regret after 6 months"], [LEAD]),
   persona("Meera Joshi", "Tier-2 Android switcher", "31", "Indore", "School teacher", "₹7 LPA", "If it breaks, where do I even take it here?", ["Careful", "Family-first", "Practical"], ["Reliable phone for 5 years"], "Travel abroad with family", 2, "Basic", ["Service far away", "Moving WhatsApp data"], ["Local retailer", "WhatsApp"], ["Nearby service", "Easy setup"], ["Repair in 2 days"], ["Tier-2 service promise"]),
   persona("Arjun Malhotra", "Upgrader, Pro owner", "38", "Mumbai", "Founder", "₹45 LPA", "Is the Duo worth ₹3 lakh, or is the 18 Pro enough?", ["Early adopter", "Busy", "Value-conscious"], ["Best camera and AI"], "Scale his company", 5, "Expert", ["AI hype vs reality"], ["Apple Store", "X", "Podcasts"], ["Feature explainer", "Trade-in"], ["Clear reason to upgrade"], [LEAD, "AI explainer"])],
  "source": SRCWB, "updated": U}]})

out = os.path.join(os.path.dirname(__file__), "..", "framer-src")
open(os.path.join(out, "AppleData.tsx.txt"), "w").write("// Apple base dashboard data (generated by gen/apple_gen.py). V verified, C calculated, S simulated, H hypothesis, O opinion.\nexport const APPLE: any = " + json.dumps(data, ensure_ascii=False, indent=1) + "\n")
open(os.path.join(out, "ApplePM.tsx.txt"), "w").write("// Product-management lifecycle tabs for Apple (generated by gen/apple_gen.py). V verified, C calculated, S simulated, H hypothesis.\n// Independent case study by Priya Garg. Not affiliated with Apple. Proto-personas and concepts are hypotheses until primary research is run and Phase 5 is approved.\nexport const APPLE_PM: any[] = " + json.dumps(pm, ensure_ascii=False, indent=1) + "\n")
print("ok", len(tabs), len(pm))
