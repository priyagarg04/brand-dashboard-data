# Generates ZyppData.tsx and ZyppPM.tsx for the Framer Product Intelligence Dashboard.
# Classes: V verified, C calculated, S simulated, H hypothesis, O opinion.
# Independent case study by Priya Garg. Not affiliated with Zypp Electric.
import json, os

UPD = "10 Dec 2026"
WB = "Zypp workbook Phases 1-4 (Notion, Dec 2026)"
FIN = "Zypp RoC filings via Inc42 (FY26) and Entrackr (FY25)"
SRC_PM = WB + ": RoC filings (Inc42, Entrackr), Business Standard (Nov 2025), ThePrint (2026), Redseer (2026)"

def kpi(label, cls, value, note=None, tone=None, source=None):
    d = {"label": label, "cls": cls, "value": value}
    if note: d["note"] = note
    if tone: d["tone"] = tone
    if source: d["source"] = source
    return d

def it(head, body, cls=None):
    d = {"head": head, "body": body}
    if cls: d["cls"] = cls
    return d

def card(head, body, tag=None, bullets=None, cls="H"):
    d = {"head": head}
    if tag: d["tag"] = tag
    d["body"] = body
    if bullets: d["bullets"] = bullets
    d["cls"] = cls
    return d

def table(title, cls, cols, rows, source, span=None, limits=None):
    d = {"type": "table", "title": title, "cls": cls, "search": False,
         "cols": [{"key": k, "label": l} for k, l in cols], "rows": rows,
         "source": source, "updated": UPD}
    if span: d["span"] = span
    if limits: d["limits"] = limits
    return d

def bars(title, cls, unit, rows, source, limits=None, assumptions=None):
    d = {"type": "bars", "title": title, "cls": cls, "unit": unit,
         "rows": [{"label": l, "value": v} for l, v in rows], "source": source, "updated": UPD}
    if limits: d["limits"] = limits
    if assumptions: d["assumptions"] = assumptions
    return d

def text(title, cls, items=None, quote=None, paras=None, source=WB, span=None):
    d = {"type": "text", "title": title, "cls": cls}
    if span: d["span"] = span
    if quote: d["quote"] = quote
    if items: d["items"] = items
    if paras: d["paras"] = paras
    d["source"] = source; d["updated"] = UPD
    return d

def cards(title, cls, cs, source=SRC_PM, sub=None):
    d = {"type": "cards", "span": 2, "title": title}
    if sub: d["sub"] = sub
    d.update({"cls": cls, "cards": cs, "source": source, "updated": UPD})
    return d

CORE = "Every hour my scooter isn't moving is money I don't earn, and I can't plan around swaps and repairs."

theme = {
    "fontImport": "https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap",
    "headFont": "'Poppins', system-ui, sans-serif",
    "bodyFont": "'Poppins', system-ui, sans-serif",
    "colors": {"cream": "#F3F8F4", "paper": "#FFFFFF", "sand": "#E2EFE6", "forest": "#145A32",
               "deep": "#0D1F14", "terra": "#2BB673", "terraL": "#9BE0BC", "sage": "#4E6B5A",
               "rule": "#D5E6DA", "calc": "#3D7EA6", "faint": "#EAF5EE", "heatRgb": "43,182,115",
               "side": "#0D1F14"},
    "palette": ["#2BB673", "#145A32", "#3D7EA6", "#F2B134", "#9BE0BC", "#E4572E", "#9AA9A0", "#0D1F14"],
    "wordmark": {"text": "zypp", "font": "'Poppins', system-ui, sans-serif", "weight": 800, "italic": False,
                 "upper": False, "tracking": "-0.02em", "sideColor": "#2BB673", "bg": "#0D1F14",
                 "color": "#2BB673", "size": 46},
    "tagline": "Zero-emission last-mile delivery",
    "sideAccent": "#2BB673",
    "swatches": [{"name": "Zypp Green", "hex": "#2BB673"}, {"name": "Forest", "hex": "#145A32"},
                 {"name": "Ink", "hex": "#0D1F14"}, {"name": "Charge Yellow", "hex": "#F2B134"},
                 {"name": "Mint", "hex": "#9BE0BC"}, {"name": "Mist", "hex": "#F3F8F4"}],
    "type": [{"role": "Headlines", "css": "'Poppins', system-ui, sans-serif", "weight": 800, "size": 30,
              "sample": "Zero-emission delivery", "note": "Poppins is a free geometric sans close to Zypp's app and site type."},
             {"role": "Body", "css": "'Poppins', system-ui, sans-serif", "weight": 400, "size": 16,
              "sample": "EV scooters for delivery riders", "note": "Same family for UI text."}],
    "identity": ["Logo: lowercase 'zypp' wordmark in green.",
                 "Colour: electric green on dark ink; green scooters with branded top boxes.",
                 "Voice: B2B, sustainability-led ('zero emission'), rider-earnings messaging in Hindi for riders.",
                 "Hex values are approximations from the public site and fleet, not official specifications."],
}

overview = {"id": "overview", "label": "Executive Overview", "status": "ready",
  "intro": "Zypp Electric is a Gurugram-based EV-as-a-service company that rents electric scooters to gig delivery riders and runs last-mile delivery for platforms such as Zomato, Swiggy, Blinkit and Zepto. It grew 15x in three years, but FY26 revenue rose only 5.2% against a ₹600 Cr target, and it is planning an IPO for FY28. Phases 1-4 are done as desk research.",
  "blocks": [
    {"type": "brandkit", "span": 2, "title": "Brand kit", "sub": "Colours and type approximated from public brand touchpoints",
     "cls": "C", "source": "Public website, app and fleet photos (Dec 2026)", "updated": UPD},
    {"type": "kpis", "items": [
      kpi("Operating revenue FY26", "V", "₹461 Cr", "+5.2% YoY", "bad", FIN),
      kpi("Net loss FY26", "V", "₹59.7 Cr", "down 45% from ₹107.5 Cr", "good", FIN),
      kpi("FY26 revenue target", "V", "₹600 Cr", "missed by ~23%", "bad", "Company statements (2025) via Inc42"),
      kpi("Fleet", "V", "~20,000 EVs", "Nov 2025, company-stated", None, "Business Standard (24 Nov 2025)"),
      kpi("Funding raised", "V", "~$76.5M", "ENEOS lead; Gogoro $25M (2023)", None, "Press reports (2023-2025)"),
      kpi("IPO plan", "V", "Up to $200M", "targeted FY28", None, "Inc42 (2026)")]},
    {"type": "xy", "title": "Revenue and net loss, FY24-FY26", "cls": "V",
     "labels": ["FY24", "FY25", "FY26"],
     "series": [{"name": "Operating revenue ₹ Cr", "values": [293, 438, 461]},
                {"name": "Net loss ₹ Cr", "values": [-89.5, -107.5, -59.7]}],
     "unit": "₹ Cr", "source": "RoC filings via Entrackr (FY25) and Inc42 (FY26); FY22 revenue was ₹25 Cr",
     "def": "Operating revenue; loss shown as negative", "updated": UPD},
    text("Key findings (Phases 1-4)", "V", quote=CORE, items=[
      it("Growth stalled:", "revenue grew 50% in FY25 but only 5.2% in FY26, against a ₹600 Cr target.", "V"),
      it("Mix is shifting:", "delivery services were flat at ₹322 Cr; EV rentals grew 24% to ₹138 Cr.", "V"),
      it("Riders are the cost:", "rider expenses were ₹335 Cr, 72.6% of revenue; battery swap cost rose 40%.", "V"),
      it("Story vs filings:", "company claims (fleet 'doubled', EBITDA positive) are not visible in filed accounts yet.", "C"),
      it("Rider pain:", "swaps and repairs can take up to 1.5 h a day, worth ~₹3,400 a month to a rider.", "C")]),
    text("Executive recommendation", "H", paras=[
      "Sell riders uptime, not scooters: a 'no ride, no rent' guarantee that credits rent for downtime caused by swaps or repairs. This is a pricing and operations change and should ship first.",
      "Then test swap-demand forecasting so batteries are where riders will be, and part-time shift passes for the 90% of gig workers who work part-time. Product selection waits for Phase 5 and primary research."])]}

market = {"id": "market", "label": "Market Intelligence", "status": "ready",
  "intro": "Zypp sells into India's last-mile delivery economy. Demand comes from the number of gig delivery riders, quick commerce growth, and rules that push platforms to electrify fleets.",
  "blocks": [
    {"type": "kpis", "items": [
      kpi("Delivery gig workers 2025", "V", "2.4M", None, None, "Redseer (2026)"),
      kpi("Delivery gig workers 2030", "V", "5-7M", "forecast", None, "Redseer (2026)"),
      kpi("TAM (EV rental + delivery services)", "C", "~₹22,500 Cr", "riders × annual rent", None, "Calculated, Phase 2"),
      kpi("SAM (6 cities, 2W EV)", "H", "~₹5,600 Cr", "hypothesis", None, "Phase 2 estimate"),
      kpi("Zypp share of SAM", "C", "~8%", "rental-only ~2.5%", None, "Calculated")]},
    bars("Delivery gig workers in India", "V", "M people", [("2025", 2.4), ("2030 low", 5), ("2030 high", 7)],
         "Redseer, India gig workers (2026)"),
    bars("Market sizing", "C", "₹ Cr", [("TAM", 22500), ("SAM (hypothesis)", 5600), ("Zypp FY26 revenue", 461)],
         "Phase 2 calculation", assumptions=["TAM = riders on EV rent × ~₹7,500/month", "SAM limited to Zypp's 6 cities"]),
    text("Demand drivers and risks", "V", items=[
      it("Regulation:", "Delhi aggregator scheme (notified 21 Nov 2023) requires 100% electric 2W fleets within 4 years."),
      it("Quick commerce:", "dark-store delivery needs dense, short-hop fleets in metros."),
      it("Part-time riders:", "over 90% of gig workers are part-time, but rent is weekly (₹1,500-2,100)."),
      it("Risk:", "platforms (Zomato, Swiggy, Zepto) can build or contract their own EV fleets.")],
      source="Delhi Transport Dept (2023), ThePrint (2026), Redseer (2026)")]}

competitor = {"id": "competitor", "label": "Competitor Intelligence", "status": "ready",
  "intro": "Zypp competes with other EV fleet operators (Yulu, EVeez, Alt Mobility, Bijliride), battery-swap networks, and fleets the platforms own. Revenue is not like-for-like: Zypp books delivery-service billings gross, with rider pay passing through.",
  "blocks": [
    table("Competitor benchmarks", "V", [("label", "Company"), ("rev", "Revenue"), ("profit", "Profit"), ("fleet", "Fleet"), ("funding", "Funding"), ("pos", "Positioning")], [
      {"label": "Zypp Electric", "rev": "₹461 Cr (FY26)", "profit": "Loss ₹59.7 Cr", "fleet": "~20k", "funding": "~$76.5M", "pos": "Rental + managed delivery"},
      {"label": "Yulu", "rev": "₹281 Cr (FY26)", "profit": "Loss ₹97 Cr", "fleet": "~50k", "funding": "$93M Series C", "pos": "Rental, Magna + Bajaj tie-up"},
      {"label": "EVeez", "rev": "n/a", "profit": "n/a", "fleet": "n/a", "funding": "$5.4M", "pos": "Rental for gig riders"},
      {"label": "Alt Mobility", "rev": "n/a", "profit": "n/a", "fleet": "n/a", "funding": "$10M", "pos": "EV leasing to fleets"},
      {"label": "Platform-owned fleets", "rev": "n/a", "profit": "n/a", "fleet": "Growing", "funding": "Platform capex", "pos": "In-house or contracted"}],
      "Inc42, Entrackr (2026); Tracxn; company press", span=2,
      limits="Zypp revenue includes delivery-service billings (gross); Yulu is mostly rental. Fleet sizes are company-stated."),
    bars("Revenue, latest year", "V", "₹ Cr", [("Zypp", 461), ("Yulu", 281)], "Inc42, Entrackr (2026)",
         limits="Not like-for-like (gross delivery billings vs rental)."),
    bars("Revenue per fleet vehicle (FY26)", "C", "₹ lakh", [("Zypp", 2.3), ("Yulu", 0.56)],
         "Calculated: revenue ÷ company-stated fleet",
         assumptions=["Fleet sizes are company-stated and unaudited", "Zypp revenue is gross of rider pay"]),
    text("Competitive read", "H", items=[
      it("Where Zypp wins:", "B2B platform contracts, managed delivery and franchise-funded fleet (FOCO)."),
      it("Where it loses:", "fleet scale vs Yulu, and no owned battery network (swap cost +40%)."),
      it("White space:", "no operator sells guaranteed uptime or part-time shift passes."),
      it("Gaps in this pass:", "Play Store reviews, social followers and Similarweb data not captured from cloud tools.")])]}

customer = {"id": "customer", "label": "Customer Intelligence", "status": "ready",
  "intro": "Desk research only: survey and interviews have not been run. Zypp has two customers: riders who rent scooters, and platforms and dark stores that buy delivery capacity.",
  "blocks": [
    bars("Rider economics (estimate)", "C", "₹ per month", [("Rent (weekly ₹1,500-2,100, mid)", 7700), ("Income lost to downtime", 3400)],
         "ThePrint (2026); downtime value calculated in Phase 4",
         assumptions=["1.5 h/day lost × 26 days × ~₹87/h earnings"]),
    {"type": "xy", "title": "Simulated churn by daily downtime", "cls": "S",
     "labels": ["<30 min", "30-60 min", "60-90 min", ">90 min"],
     "series": [{"name": "Monthly rider churn %", "values": [8, 12, 18, 27]}],
     "unit": "%", "source": "Simulated for illustration (Phase 4); not company data", "updated": UPD,
     "assumptions": ["Shape assumes churn rises with downtime; to be tested with Zypp-like rider data"]},
    table("Segments", "H", [("label", "Segment"), ("need", "Main need"), ("pain", "Top pain")], [
      {"label": "Full-time food/QC rider", "need": "Max earning hours", "pain": "Swap queues, repairs"},
      {"label": "Part-time / student rider", "need": "Flexible hours", "pain": "Weekly rent for few hours"},
      {"label": "Dark-store / fleet lead", "need": "Reliable riders per shift", "pain": "No-shows, idle vehicles"},
      {"label": "FOCO franchise investor", "need": "Predictable return", "pain": "Utilisation risk"}], WB),
    text("Core problem (hypothesis)", "H", quote=CORE, items=[
      it("Moment:", "a peak-hour battery swap or a breakdown mid-shift."),
      it("Non-AI fix first:", "rent credit for downtime ('no ride, no rent')."),
      it("Possible AI role:", "swap-demand forecasting and predictive maintenance, to test in Phase 5."),
      it("Validation needed:", "rider survey n≥300 and 12-15 interviews (kit in the Phase 4 page).")])]}

financial = {"id": "financial", "label": "Financial Intelligence", "status": "ready",
  "intro": "Zypp halved its loss in FY26 mainly by cutting costs, while growth stalled. Rider pay is almost three-quarters of revenue, so margin depends on utilisation.",
  "blocks": [
    bars("Revenue mix FY26", "V", "₹ Cr", [("Delivery services", 322.4), ("EV rentals", 137.7)], FIN),
    bars("Where ₹100 of revenue goes (FY26)", "C", "₹", [("Rider expenses", 72.6), ("Employees", 13.9), ("Battery swaps", 5.2), ("Other costs", 24.3)],
         "Calculated from FY26 filings (total expenses ₹534.8 Cr = ₹116 per ₹100)",
         limits="Bars sum to ₹116: Zypp spends more than it earns."),
    {"type": "kpis", "items": [
      kpi("Cost per ₹1 revenue", "C", "₹1.16", "FY25 ₹1.27", "good", "Calculated from filings"),
      kpi("Swap cost growth", "V", "+40%", "₹24 Cr", "bad", FIN),
      kpi("Cash (Mar 2025)", "V", "₹72.5 Cr", None, None, "Entrackr (FY25)"),
      kpi("FOCO franchise", "V", "₹45 lakh / 100 EVs", "₹60-66 lakh back over 36 months (company claim)", None, "Zypp FOCO franchise page (2025), company claim")]},
    table("Financial history", "V", [("label", "Year"), ("rev", "Revenue ₹ Cr"), ("loss", "Net loss ₹ Cr"), ("growth", "Growth")], [
      {"label": "FY24", "rev": 293, "loss": 89.5, "growth": "+176%"},
      {"label": "FY25", "rev": 438, "loss": 107.5, "growth": "+50%"},
      {"label": "FY26", "rev": 461, "loss": 59.7, "growth": "+5.2%"}], FIN,
      limits="FY25 revenue appears as ₹455 / ₹448 / ₹438 Cr in different sources; the audited RoC figure ₹438 Cr is used.")]}

ai = {"id": "ai", "label": "AI Architecture", "status": "partial",
  "intro": "Zypp uses software and some AI for fleet operations. A consumer-facing AI architecture comes in Phase 8, after Phase 5 selects the opportunity.",
  "blocks": [
    {"type": "planned", "text": "Target architecture is later-phase work. Below is Zypp's publicly described tech stack."},
    cards("Zypp tech stack (public)", "V", [
      card("FleetEase.ai", "Fleet management SaaS sold to other operators; ~₹40 lakh a year revenue.", "SaaS", cls="V"),
      card("Rider app", "Booking, rent payment, swap station finder and support for riders.", "Riders", cls="V"),
      card("IoT telematics", "GPS and battery data on scooters for tracking (company-described).", "Fleet", cls="V"),
      card("Partner swap networks", "Battery swapping through third-party swap networks; swap cost ₹24 Cr in FY26 (+40%).", "Energy", cls="V")],
      source="Company site and press (2025-2026); 'Fleekies.ai' in Inc42 = FleetEase.ai"),
    text("Opportunity (hypothesis)", "H", items=[
      it("Gap:", "telematics data is used for tracking, not to cut rider downtime."),
      it("Candidate:", "swap-demand forecasting plus predictive maintenance alerts."),
      it("Does it need AI?", "forecasting yes; the uptime guarantee itself is a pricing rule, no AI.")])]}

def planned(i, label, t):
    return {"id": i, "label": label, "status": "planned", "blocks": [{"type": "planned", "text": t}]}

autopsy = {"id": "autopsy", "label": "Brand Autopsy", "status": "ready",
  "intro": "Opinion section, argued from the evidence in the full 22-section Brand Autopsy in Notion.",
  "blocks": [
    text("Verdict and hot takes", "O", span=2,
      quote="5.7 / 10. A real business riding a real tailwind, but it sells scooters by the week when riders buy hours of earning.",
      items=[it("Moat:", "narrow (2.5/5): platform contracts and franchise capital, not technology or brand.", "O"),
             it("Hot take:", "Zypp's riders don't want a scooter. They want the scooter to be moving.", "O"),
             it("Hot take:", "Growth of 5% the year before an IPO pitch is not a blip. It's the question every banker will ask.", "O"),
             it("Hot take:", "73 paise of every rupee goes to riders. Zypp is a staffing company with batteries.", "O"),
             it("Hot take:", "Battery swaps got 40% more expensive. Not owning the energy layer is the risk.", "O"),
             it("Hot take:", "Reconcile the story before the DRHP: three FY25 revenue numbers is two too many.", "O"),
             it("UAmore relevance:", "★★: different market; the lesson is to sell the outcome, not the product.", "O")],
      source="Zypp Electric Brand Autopsy (Notion, Dec 2026)"),
    table("Analyst scorecard", "O", [("label", "Dimension"), ("s", "Score /10")], [
      {"label": "Brand clarity", "s": 6}, {"label": "Product innovation", "s": 5}, {"label": "Marketing effectiveness", "s": 5},
      {"label": "Business model strength", "s": 5}, {"label": "Moat", "s": 5}, {"label": "Scalability", "s": 7},
      {"label": "Execution quality", "s": 6}, {"label": "Overall", "s": 5.7}], "Zypp Electric Brand Autopsy (Notion, Dec 2026)")]}

DATA = {"name": "Zypp Electric", "focus": "EV-as-a-service for last-mile delivery", "accent": "#2BB673",
        "liveSlug": "zypp", "theme": theme, "asOf": UPD,
        "entities": ["Zypp Electric", "Yulu", "EVeez", "Alt Mobility", "Bijliride", "Platform fleets"],
        "disclosure": "Independent case study by Priya Garg. Not affiliated with, endorsed by or based on confidential information from Zypp Electric. Figures marked Verified come from public sources named under each chart; fleet and utilisation figures are company-stated and unaudited. Simulated figures are illustrations, not company data. No AI backend is connected to this dashboard; nothing here is AI-generated at runtime.",
        "tabs": [overview, market, competitor, customer, financial, ai,
                 planned("strategy", "Product Strategy", "Phase 5 (opportunity scoring and product selection) is next, after primary research. Working hypothesis: 'no ride, no rent' uptime guarantee first, then swap-demand forecasting."),
                 planned("roadmap", "Roadmap", "Quarterly roadmap and PRD come after Phase 5 selects the product."),
                 planned("analytics", "Analytics", "Rider retention, utilisation and uptime models come in later phases; Zypp publishes no cohort data."),
                 planned("recs", "Recommendations", "Ranked recommendations with evidence come after Phases 5-8."),
                 autopsy]}

# ---------------- PM tabs ----------------
G = "Product management"
PM = [
 {"id": "pm-lifecycle", "group": G, "label": "Product Lifecycle", "status": "ready",
  "intro": "End-to-end lifecycle for the working concept, Zypp Uptime Guarantee (a hypothesis until Phase 5): conceive, plan, develop, test, launch, deliver, retire. Then where each Zypp line sits on the product life cycle.",
  "blocks": [
   {"type": "stages", "span": 2, "title": "Lifecycle plan: Zypp Uptime Guarantee", "sub": "Click a stage for activities, owners, exit gate and metrics", "cls": "H",
    "stages": [
     {"name": "Conceive", "status": "now", "what": "Turn the core problem “" + CORE + "” into a concept: rent credit for downtime caused by swaps or repairs (non-AI, ships first), then swap-demand forecasting to stop the downtime happening.", "cls": "H",
      "fields": [{"k": "Inputs", "v": ["Phases 1-4 desk research (done)", "Up to 1.5 h/day lost to swaps", "Rider expenses 72.6% of revenue"]},
                 {"k": "Exit gate", "v": "Rider survey n≥300 confirms downtime is a top-3 reason to quit or switch"}]},
     {"name": "Plan", "status": "next", "what": "Size the cost of credits against churn saved; write the PRD.", "cls": "H",
      "fields": [{"k": "Sizing", "v": "~20k fleet; EV rentals ₹138 Cr (+24%)"},
                 {"k": "Exit gate", "v": "Credits cost less than the churn and re-onboarding they prevent"}]},
     {"name": "Develop", "status": "next", "what": "Smallest version: automatic rent credit when telematics shows the scooter waiting at a swap station or in repair beyond a threshold.", "cls": "H",
      "fields": [{"k": "MVP scope", "v": ["Downtime detection from IoT data", "Auto credit in rider app", "Weekly uptime statement"]},
                 {"k": "Not in MVP", "v": "ML swap forecasting"}]},
     {"name": "Test", "status": "later", "what": "Pilot in one city hub with a control hub.", "cls": "H",
      "fields": [{"k": "Primary metric", "v": "Rider 8-week retention"}, {"k": "Guardrails", "v": ["Credit cost per rider", "Fraud (false downtime)"]}]},
     {"name": "Launch", "status": "later", "what": "Roll out across Delhi NCR, then Bengaluru and Hyderabad; market it on rider onboarding.", "cls": "H",
      "fields": [{"k": "Channels", "v": ["Rider app", "Hub onboarding", "Platform partner briefings"]}]},
     {"name": "Deliver", "status": "later", "what": "Tune thresholds, add forecasting so swap stations hold charged batteries at peak.", "cls": "H",
      "fields": [{"k": "Owner", "v": "Rider PM + fleet ops"}]},
     {"name": "Retire", "status": "later", "what": "Fold credits into pricing if downtime falls under 20 min/day.", "cls": "H",
      "fields": [{"k": "Trigger", "v": "Downtime consistently low"}]}],
    "source": SRC_PM, "updated": UPD},
   {"type": "plc", "span": 2, "title": "Zypp lines on the product life cycle", "sub": "Placement is analyst judgement from reported growth; hover a dot for the move", "cls": "C",
    "items": [
     {"name": "Managed delivery services", "short": "Delivery", "stage": "Maturity", "note": "₹322 Cr, flat", "move": "Protect margin, renegotiate", "cls": "V"},
     {"name": "EV rentals to riders", "short": "Rentals", "stage": "Growth", "note": "₹138 Cr, +24%", "move": "Uptime guarantee", "cls": "V"},
     {"name": "FOCO franchise fleet", "short": "FOCO", "stage": "Growth", "t": 0.2, "note": "Investor-funded EVs", "move": "Prove returns", "cls": "H"},
     {"name": "FleetEase.ai SaaS", "short": "FleetEase", "stage": "Introduction", "note": "~₹40 lakh/yr", "move": "Keep small or spin out", "cls": "V"},
     {"name": "Part-time shift passes", "short": "Shift pass", "stage": "Introduction", "t": 0.1, "note": "Concept", "move": "Test", "cls": "H"}],
    "source": SRC_PM, "updated": UPD}]},
 {"id": "pm-upstream", "group": G, "label": "Portfolio & Upstream Strategy", "status": "ready",
  "intro": "Upstream product management: vision, portfolio fit, new concepts aimed at profit and the call on what to build first.",
  "blocks": [
   text("Vision and value alignment", "V", quote="Zero-emission last-mile delivery.", items=[
     it("Mission:", "electrify India's last-mile delivery fleets.", "V"),
     it("Profit:", "FY26 loss ₹59.7 Cr; IPO targeted FY28.", "V"),
     it("Test for every concept:", "does it add earning hours for the rider?", "H")], source=SRC_PM),
   table("Portfolio map and fit", "C", [("label", "Line"), ("role", "Role"), ("signal", "Signal"), ("fit", "Fit")], [
     {"label": "Managed delivery", "role": "Cash cow (thin)", "signal": "Flat", "fit": "Medium"},
     {"label": "EV rentals", "role": "Star", "signal": "+24%", "fit": "High"},
     {"label": "FOCO franchise", "role": "Capital engine", "signal": "Growing", "fit": "High"},
     {"label": "FleetEase.ai", "role": "Question mark", "signal": "Tiny", "fit": "Low"}], SRC_PM),
   cards("New product concepts to grow profit", "H", [
     card("No ride, no rent", "Rent credit when swaps or repairs stop a rider earning.", "Non-AI · ships first", ["Lever: retention, utilisation", "Evidence: up to 1.5 h/day lost", "Risk: credit cost, gaming"]),
     card("Swap-demand forecasting", "Predict where and when batteries will be needed; pre-position charged packs.", "Lead AI concept", ["Lever: lower swap time and cost", "Risk: depends on partner station data"]),
     card("Part-time shift passes", "Daily or 4-hour passes for part-time riders instead of weekly rent.", "Pricing", ["Lever: new segment (90% part-time)", "Risk: lower fleet utilisation"]),
     card("Predictive maintenance", "Flag scooters likely to break down from telematics data.", "AI, later", ["Lever: fewer mid-shift failures", "Risk: data quality"])],
     sub="Each concept states the profit lever, the evidence and the risk")]},
 {"id": "pm-downstream", "group": G, "label": "Downstream: GTM, Sales & Ops", "status": "ready",
  "intro": "How the lead concept reaches riders and platform partners, and how it is run.",
  "blocks": [
   cards("Go-to-market channels", "H", [
     card("Rider hubs", "Explain the guarantee at onboarding; show weekly uptime statements.", "Primary"),
     card("Rider app", "Live credit balance and nearest charged swap station."),
     card("Platform partners", "Pitch higher rider availability per shift to Zomato, Blinkit, Zepto.", "B2B"),
     card("FOCO investors", "Show uptime data as proof of utilisation and returns.", "Capital")]),
   cards("Operations", "H", [
     card("Downtime rules", "Clear thresholds and evidence from telematics; appeals in-app."),
     card("Swap partners", "Data-sharing SLAs with battery-swap networks."),
     card("Fraud checks", "Flag patterns of false downtime.")]),
   table("Launch KPIs", "H", [("label", "KPI"), ("target", "Target")], [
     {"label": "Rider 8-week retention", "target": "+10% vs control hub"},
     {"label": "Average daily downtime", "target": "< 45 min"},
     {"label": "Credit cost per active rider", "target": "< ₹300/month"},
     {"label": "Fleet utilisation", "target": "Hold ≥ 85% (company-stated baseline)"}], SRC_PM)]},
 {"id": "pm-systems", "group": G, "label": "Internal & External Products", "status": "ready",
  "intro": "The internal systems (HRIS, CRM, ERP) and external products the concept depends on.",
  "blocks": [
   cards("Internal systems", "H", [
     card("Rider HRIS / onboarding", "KYC, deposits, training and rider records.", "HRIS"),
     card("Partner CRM", "Platform contracts, SLAs and FOCO investor reporting.", "CRM"),
     card("ERP + fleet ledger", "Vehicle assets, depreciation, swap and repair costs.", "ERP"),
     card("Telematics data platform", "GPS, battery and status events for every scooter.", "Data")]),
   cards("External products", "V", [
     card("Electric scooters", "Low-speed and high-speed 2W EVs from OEM partners.", cls="V"),
     card("Rider app", "Booking, payments, swap finder and support.", cls="V"),
     card("FleetEase.ai", "Fleet SaaS sold to other operators.", cls="V")], source="Company site and press (2025-2026)")]},
 {"id": "pm-voc", "group": G, "label": "Voice of Customer & Research", "status": "ready",
  "intro": "What riders and partners say in public sources, and the research still to run.",
  "blocks": [
   text("What we heard (desk research)", "V", quote=CORE, items=[
     it("Swap queues:", "riders report waiting at swap stations at peak hours (ThePrint, 2026).", "V"),
     it("Rent pressure:", "weekly rent ₹1,500-2,100 plus a ₹500-2,500 deposit.", "V"),
     it("Part-time reality:", "over 90% of gig workers are part-time (Redseer).", "V")], source="ThePrint (2026), Redseer (2026)"),
   table("Needs vs today", "H", [("label", "Need"), ("now", "Today"), ("gap", "Gap")], [
     {"label": "Keep earning all shift", "now": "Swap queues, repairs", "gap": "High"},
     {"label": "Pay for hours I ride", "now": "Weekly rent", "gap": "High"},
     {"label": "Know where a charged battery is", "now": "Station finder, no stock view", "gap": "Medium"},
     {"label": "Fast help when it breaks", "now": "Hub support", "gap": "Medium"}], WB),
   cards("Research plan (not yet run)", "H", [
     card("Rider survey", "n≥300 riders across 3 cities; downtime, rent, switching."),
     card("Interviews", "12-15 riders and 4 dark-store leads."),
     card("Telematics study", "Measure real swap and repair downtime per rider.")])]},
 {"id": "pm-brief", "group": G, "label": "Roadmap Brief & Risk", "status": "ready",
  "intro": "One-page brief for the working concept, with horizons and risks.",
  "blocks": [
   cards("Brief", "H", [
     card("What", "Uptime guarantee (rent credit for downtime) plus swap-demand forecasting."),
     card("Why", "Rider time is the product; downtime drives churn and wastes fleet."),
     card("Who", "Full-time delivery riders first, then part-time riders."),
     card("Success", "Retention up, downtime down, credit cost under control.")]),
   table("Roadmap horizons", "H", [("label", "Horizon"), ("what", "What")], [
     {"label": "Now", "what": "Run rider survey and telematics downtime study"},
     {"label": "Next", "what": "Pilot uptime guarantee in one Delhi NCR hub"},
     {"label": "Later", "what": "Swap-demand forecasting; part-time shift passes"}], SRC_PM),
   cards("Risks and mitigations", "H", [
     card("Credit cost too high", "Mitigate: cap credits per week; start with one hub."),
     card("Gaming", "Mitigate: telematics evidence plus anomaly checks."),
     card("Partner data access", "Mitigate: data SLAs with swap networks."),
     card("Platform in-sourcing", "Mitigate: make Zypp riders the most available on the market.")])]},
 {"id": "pm-personas", "group": G, "label": "Customer Personas", "status": "ready",
  "intro": "Proto-personas from desk research; to be validated with interviews.",
  "blocks": [
   {"type": "personas", "span": 2, "title": "Zypp personas", "cls": "H", "personas": [
     {"name": "Ravi Kumar", "segment": "Full-time QC rider", "age": "27", "location": "Gurugram", "occupation": "Delivery rider (Blinkit, Zepto)",
      "income": "~₹22k/month", "quote": "Half an hour in the swap queue is two orders gone.", "personality": ["Hard-working", "Price-sensitive", "Practical"],
      "goals": ["Max orders per shift", "Send money home"], "dreams": "Own a scooter or a small shop", "skill": 3, "skillLabel": "Confident",
      "frustrations": ["Swap queues", "Breakdowns mid-shift"], "channels": ["WhatsApp", "Hub", "Rider app"],
      "features": ["Rent credit", "Charged-battery finder"], "satisfaction": ["Full shifts without stops"], "build": ["No ride, no rent", "Swap forecasting"],
      "cls": "H", "basis": "Desk research proto-persona"},
     {"name": "Sumit Yadav", "segment": "Part-time student rider", "age": "20", "location": "Noida", "occupation": "College student",
      "income": "~₹8k/month", "quote": "I ride 4 hours in the evening. Why pay for a whole week?", "personality": ["Flexible", "Digital-first", "Budget-tight"],
      "goals": ["Pay fees", "Flexible hours"], "dreams": "A desk job after college", "skill": 4, "skillLabel": "Power user",
      "frustrations": ["Weekly rent", "Deposit"], "channels": ["Instagram", "YouTube", "Rider app"],
      "features": ["Shift passes", "Low deposit"], "satisfaction": ["Pay only for hours ridden"], "build": ["Part-time shift passes"],
      "cls": "H", "basis": "Desk research proto-persona"},
     {"name": "Neha Batra", "segment": "Dark-store operations lead", "age": "32", "location": "Bengaluru", "occupation": "QC dark-store manager",
      "income": "₹9 LPA", "quote": "I need riders on the road at 8 pm, not at a swap station.", "personality": ["Target-driven", "Organised", "Impatient"],
      "goals": ["Hit delivery SLAs", "Fewer no-shows"], "dreams": "Run a city cluster", "skill": 3, "skillLabel": "Confident",
      "frustrations": ["Rider no-shows", "Idle vehicles"], "channels": ["Email", "Partner dashboard", "Calls"],
      "features": ["Rider availability view", "Uptime reports"], "satisfaction": ["Peak-hour coverage"], "build": ["Uptime guarantee", "Partner dashboard"],
      "cls": "H", "basis": "Desk research proto-persona"}],
    "source": SRC_PM, "updated": UPD}]}]

here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "ZyppData.tsx"), "w") as f:
    f.write("// Zypp Electric base dashboard data (generated by zypp_spec.py). V verified, C calculated, S simulated, H hypothesis, O opinion.\n")
    f.write("// Independent case study by Priya Garg. Not affiliated with Zypp Electric.\n")
    f.write("export const ZYPP: any = " + json.dumps(DATA, ensure_ascii=False, indent=1) + "\n")
with open(os.path.join(here, "ZyppPM.tsx"), "w") as f:
    f.write("// Product-management lifecycle tabs for Zypp Electric (generated by zypp_spec.py). Proto-personas and concepts are hypotheses until primary research is run.\n")
    f.write("export const ZYPP_PM: any[] = " + json.dumps(PM, ensure_ascii=False, indent=1) + "\n")
print("ok")
