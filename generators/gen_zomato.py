# Generates ZomatoData.tsx and ZomatoPM.tsx for the Framer ProductDashboard engine.
import json, os
U = "10 Dec 2026"
SRC_ALL = "Zomato workbook Phases 1-4 (Notion, Dec 2026): Eternal Q2 FY27 shareholder letter (21 Oct 2026), Finology (22 Oct 2026), Inc42, Business Today, LocalCircles (Jan 2026), Redseer via Business Today (Jul 2026)"
SHL = "Eternal Q2 FY27 shareholder letter (NSE filing, 21 Oct 2026)"
RED = "#E23744"
F = "'Poppins', system-ui, sans-serif"
def it(h, b, c): return {"head": h, "body": b, "cls": c}

theme = {
 "fontImport": "https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;800&display=swap",
 "headFont": F, "bodyFont": F,
 "colors": {"cream": "#FFF5F6", "paper": "#FFFFFF", "sand": "#F8E1E4", "forest": "#1C1C1C", "deep": "#111111",
   "terra": RED, "terraL": "#F59AA3", "sage": "#5E5E5E", "rule": "#EEDADD", "calc": "#7A4A50", "faint": "#FDECEE",
   "heatRgb": "226,55,68", "side": "#1C1C1C"},
 "palette": [RED, "#1C1C1C", "#F8C51C", "#257E3E", "#F59AA3", "#8C8C8C", "#7A4A50", "#2B6CB0"],
 "wordmark": {"text": "zomato", "font": F, "weight": 800, "italic": True, "upper": False, "tracking": "-0.02em",
   "sideColor": RED, "bg": RED, "color": "#FFFFFF", "size": 46},
 "tagline": "India's food delivery leader, inside a quick-commerce company",
 "sideAccent": RED,
 "swatches": [{"name": "Zomato Red", "hex": RED}, {"name": "Ink", "hex": "#1C1C1C"}, {"name": "Rating Green", "hex": "#257E3E"},
   {"name": "Gold Yellow", "hex": "#F8C51C"}, {"name": "Blush", "hex": "#FDECEE"}, {"name": "White", "hex": "#FFFFFF"}],
 "type": [
   {"role": "Headlines", "css": F, "weight": 800, "size": 30, "sample": "Better food for more people", "note": "Poppins is a free stand-in; Zomato's own typefaces are not used here."},
   {"role": "Body", "css": F, "weight": 400, "size": 16, "sample": "Order now · 30 min · ₹14.90 platform fee", "note": "Same family for UI text."}],
 "identity": [
   "Logo: lowercase italic 'zomato' wordmark, usually white on red or red on white.",
   "Colour: red-led, with green rating badges and gold for the Gold programme.",
   "Voice: witty, meme-aware push notifications and social posts.",
   "Hex values are approximations from Zomato's public app and site, not official specifications."]}

def bars(title, cls, unit, rows, source):
    return {"type": "bars", "title": title, "cls": cls, "unit": unit, "rows": [{"label": l, "value": v} for l, v in rows], "source": source, "updated": U}

def kpi(label, cls, value, note, source, tone=None):
    d = {"label": label, "cls": cls, "value": value, "note": note, "source": source}
    if tone: d["tone"] = tone
    return d

overview = {"id": "overview", "label": "Executive Overview", "status": "ready",
 "intro": "Zomato is India's food delivery leader and now the smaller half of Eternal Ltd: Blinkit's order value is 1.83x food's. Food is profitable (5.5% adjusted EBITDA margin on order value) and growing 21.5%, but its growth now leans on fees and frequency. Phases 1-4 point to one customer problem: post-order trust.",
 "blocks": [
  {"type": "brandkit", "span": 2, "title": "Brand kit", "sub": "Colours and type approximated from public brand touchpoints", "cls": "C", "source": "Public website and app (Dec 2026)", "updated": U},
  {"type": "kpis", "items": [
    kpi("Food NOV (Q2 FY27)", "V", "₹11,445 Cr", "+21.5% YoY", SHL, "good"),
    kpi("Food adj. EBITDA", "V", "₹627 Cr", "5.5% of NOV", SHL, "good"),
    kpi("Monthly transacting customers", "V", "28.0M", "+16% YoY (food)", SHL, "good"),
    kpi("Blinkit NOV", "V", "₹20,940 Cr", "1.83x food, +79.3%", SHL),
    kpi("Group PAT (Q2 FY27)", "V", "₹125 Cr", "vs consensus ₹271 Cr", "Finology (22 Oct 2026)", "bad"),
    kpi("Platform fee", "V", "₹14.90", "from ₹3 in 2023 (Mar 2026)", "Business Today (20 Mar 2026)"),
    kpi("Food revenue share vs Swiggy", "C", "61.6%", "Q1 FY27 revenue, two players only", "Calculated from company filings"),
    kpi("NOV per MTC per quarter", "C", "₹4,088", "≈ ₹1,362 a month", "Calculated from shareholder letter")]},
  {"type": "text", "title": "Key findings (Phases 1-4)", "cls": "V",
   "quote": "I don't know the real total until checkout, and if the food arrives wrong, getting it fixed is a fight.",
   "items": [
    it("Food is the cash engine:", "₹627 Cr adjusted EBITDA in Q2 FY27 funds Blinkit's expansion (2,751 stores).", "V"),
    it("Fees are doing the work:", "the platform fee went from ₹3 to ₹14.90; 55% of users think app prices are above menu prices (LocalCircles).", "V"),
    it("Quality after the order:", "56% of surveyed users received damaged or poor food; issues split packaging 27%, quality 25%, temperature 25%.", "V"),
    it("New pressure:", "restaurant-owned and zero-commission apps (Ownly ~20k restaurants in Bengaluru) and Rapido's entry target restaurants' commission pain.", "V"),
    it("Core problem:", "post-order trust (real total price, food arriving right, support that fixes it). Swiggy's case study led on discovery instead.", "H")],
   "source": SRC_ALL, "updated": U},
  {"type": "text", "title": "Executive recommendation", "cls": "H",
   "items": [
    it("Protect food's margin with trust, not more fees:", "show the all-in price on the menu and make 'arrives right or fixed in minutes' a visible promise.", "H"),
    it("Use AI only where it helps:", "photo-based refunds for damaged or wrong orders, and packaging feedback to restaurants.", "H"),
    it("Next step:", "run the primary research plan (survey n≥400, 12 interviews) before Phase 5 picks a product.", "H")],
   "source": SRC_ALL, "updated": U}]}

market = {"id": "market", "label": "Market Intelligence", "status": "ready",
 "intro": "India's food services market is about $90B and moving online slowly. Zomato and Swiggy split delivery between them, while Blinkit has already passed food inside Eternal.",
 "blocks": [
  bars("India food services market (US$ B)", "V", "$ B", [("2025", 90), ("2030E", 150)], "Redseer via Business Today (4 Jul 2026)"),
  bars("Online share of food services (%)", "V", "%", [("2025", 11), ("2030E", 18)], "Redseer via Business Today (4 Jul 2026)"),
  bars("Online food delivery SAM (US$ B)", "C", "$ B", [("2025", 9.9), ("2030E", 27)], "Calculated: market size × online share"),
  bars("Eternal Q2 FY27 order value by business (₹ Cr)", "V", "₹ Cr", [("Blinkit", 20940), ("Food delivery", 11445), ("District", 3259)], SHL),
  bars("Eternal Q2 FY27 adjusted EBITDA by segment (₹ Cr)", "V", "₹ Cr", [("Food delivery", 627), ("Blinkit", 184), ("Hyperpure", 10), ("District", -64), ("Others", -91)], "Finology (22 Oct 2026)"),
  bars("Food delivery revenue, Q1 FY27 (₹ Cr)", "V", "₹ Cr", [("Zomato", 3537), ("Swiggy", 2208)], "Company filings Q1 FY27"),
  bars("Platform fee per order (₹)", "V", "₹", [("Zomato 2023", 3), ("Zomato Mar 2026", 14.9), ("Swiggy 2026", 17.58)], "Business Today (20 Mar 2026)"),
  {"type": "text", "title": "Competitive landscape", "cls": "C", "items": [
    it("Swiggy:", "the only scaled rival in food; behind on revenue and margin, leads with Instamart in quick commerce.", "V"),
    it("Restaurant-owned apps:", "Ownly (~20k restaurants, ~50k orders a day in Bengaluru) and ONDC-based apps pitch zero commission.", "V"),
    it("Rapido and new entrants:", "testing food delivery with lower commissions (Inc42, Oct 2026).", "V"),
    it("Blinkit cannibalisation:", "ready-to-eat and Bistro-style formats blur the line between food and quick commerce.", "C"),
    it("Regulation:", "CCI scrutiny of platform practices and pressure on hidden fees.", "C")],
   "source": SRC_ALL, "updated": U}]}

customer = {"id": "customer", "label": "Customer & Trust", "status": "ready",
 "intro": "Desk research (no primary research run yet). Users like the choice and speed but distrust the final price and what happens when an order goes wrong.",
 "blocks": [
  {"type": "kpis", "items": [
    kpi("Use food delivery apps", "V", "75%", "of surveyed urban households", "LocalCircles (6 Jan 2026)"),
    kpi("Think app prices > menu", "V", "55%", "price trust gap", "LocalCircles (6 Jan 2026)", "bad"),
    kpi("Want both prices shown", "V", "87%", "app and restaurant price", "LocalCircles (6 Jan 2026)"),
    kpi("Got damaged or poor food", "V", "56%", "in the past year", "LocalCircles (6 Jan 2026)", "bad")]},
  bars("What went wrong with the food (% of issues)", "V", "%", [("Packaging", 27), ("Quality", 25), ("Temperature", 25)], "LocalCircles (6 Jan 2026)"),
  bars("Shoppers who got little benefit from discounts (%)", "V", "%", [("Little or no benefit", 45)], "LocalCircles (6 Jan 2026)"),
  {"type": "text", "title": "What customers say (desk research)", "cls": "C",
   "quote": "I don't know the real total until checkout, and if the food arrives wrong, getting it fixed is a fight.",
   "items": [
    it("Price:", "fees (platform, packaging, small-order, rain) appear late; menu prices differ from the restaurant's.", "V"),
    it("Arrival:", "spilled, cold or wrong items recur in app reviews and social complaints.", "C"),
    it("Support:", "bot-first refunds feel arbitrary; users screenshot and escalate on X.", "C"),
    it("Core problem:", "post-order trust: real total price, food arriving right, support that fixes it.", "H")],
   "source": SRC_ALL, "updated": U},
  {"type": "table", "title": "Customer segments (proto)", "cls": "H", "search": False,
   "cols": [{"key": "label", "label": "Segment"}, {"key": "need", "label": "Main need"}, {"key": "pain", "label": "Main pain"}, {"key": "lever", "label": "Lever"}],
   "rows": [
    {"label": "Metro weekday regulars", "need": "Reliable lunch and dinner", "pain": "Fees add up", "lever": "Gold, all-in price"},
    {"label": "Family weekend orderers", "need": "Big orders that arrive right", "pain": "Missing or spilled items", "lever": "Arrives-right promise"},
    {"label": "Students and first jobbers", "need": "Value", "pain": "Discounts that don't help", "lever": "Honest deals"},
    {"label": "Tier 2 newcomers", "need": "Trust in the app", "pain": "Refund uncertainty", "lever": "Fast, visible fixes"}],
   "source": "Proto-segments from desk research (hypothesis)", "updated": U}]}

autopsy = {"id": "autopsy", "label": "Brand Autopsy", "status": "ready",
 "intro": "Priya's opinionated verdict, from the full Brand Autopsy in Notion.",
 "blocks": [{"type": "text", "title": "Verdict and hot takes", "cls": "O", "span": 2,
  "quote": "7.4 / 10. Won food delivery, then made it the funding arm for Blinkit.",
  "items": [
   it("Moat:", "strong in food (4/5): restaurant network, delivery density and habit; weaker against zero-commission models.", "O"),
   it("Hot take:", "Zomato is now a quick-commerce company with a food app attached.", "O"),
   it("Hot take:", "the platform fee is the most profitable product Zomato has shipped.", "O"),
   it("Hot take:", "the next threat is restaurants leaving, not Swiggy.", "O"),
   it("Hot take:", "trust after the order is worth more than speed before it.", "O"),
   it("UAmore relevance:", "★★★★: a hidden total and a hard refund kill repeat purchase for any D2C brand.", "O")],
  "source": "Zomato Brand Autopsy (Notion, Dec 2026), hot takes HT106-HT110", "updated": U}]}

DATA = {"name": "Zomato", "focus": "Food delivery inside Eternal Ltd (with Blinkit, District and Hyperpure)",
 "accent": RED, "liveSlug": "zomato", "theme": theme, "asOf": U,
 "entities": ["Zomato", "Eternal Ltd", "Blinkit", "District", "Hyperpure", "Swiggy", "Ownly", "Rapido", "ONDC"],
 "disclosure": "Independent case study by Priya Garg. Not affiliated with, endorsed by or based on confidential information from Zomato or Eternal Ltd. Figures marked Verified come from public sources named under each chart. No AI backend is connected to this dashboard; nothing here is AI-generated at runtime.",
 "tabs": [overview, market, customer, autopsy]}

# ---------- PM tabs ----------
C = "Order Right"  # working concept name (hypothesis)
def card(head, body, cls="H", **kw):
    d = {"head": head, "body": body, "cls": cls}; d.update(kw); return d
def blk(t, **kw):
    d = {"type": t}; d.update(kw); d.setdefault("source", SRC_ALL); d.setdefault("updated", U); return d
def stage(name, status, what, fields):
    return {"name": name, "status": status, "what": what, "cls": "H", "fields": [{"k": k, "v": v} for k, v in fields]}

PM = [
 {"id": "pm-lifecycle", "group": "Product management", "label": "Product Lifecycle", "status": "ready",
  "intro": f"End-to-end lifecycle for the working concept {C} (concept hypothesis, not a Phase 5 proposal): conceive, plan, develop, test, launch, deliver, retire. Then where each part of Eternal's portfolio sits on the product life cycle.",
  "blocks": [
   blk("stages", span=2, title=f"Lifecycle plan: {C} (hypothesis)", sub="Click a stage for activities, exit gate and metrics", cls="H", stages=[
    stage("Conceive", "now", f"Problem: “I don't know the real total, and if food arrives wrong, fixing it is a fight”. Working concept: {C}, an all-in price on the menu plus a promise that a wrong, spilled or cold order is fixed or refunded within minutes from a photo. Mostly non-AI (pricing display, refund policy); AI checks the photo and routes the claim.",
      [("Inputs", ["Phases 1-4 desk research (done)", "LocalCircles: 55% see higher app prices", "56% got damaged or poor food"]), ("Concept", "All-in price + arrives-right promise"), ("Exit gate", "Survey: price surprise or bad-order fear is a top-3 reason to order less (n≥400)")]),
    stage("Plan", "next", "Size the opportunity, check portfolio fit, write the PRD. Phase 5-7 work, not started.",
      [("Sizing", "Frequency gain × 28.0M MTC vs refund cost (to be calculated in Phase 5)"), ("Portfolio fit", "Protects food's margin, Eternal's cash engine"), ("Artefacts", ["PRD", "Refund policy and cost model", "Restaurant packaging scorecard"]), ("Exit gate", "Frequency and retention gain beats refund cost")]),
    stage("Develop", "later", "Build the smallest version that proves value.",
      [("MVP", ["All-in price on menu in one city", "Photo claim with instant decision under ₹300"]), ("AI scope", "Image check for spill or wrong item; human review above threshold"), ("Exit gate", "Claim decision in under 2 minutes for 90% of claims")]),
    stage("Test", "later", "A/B test in two cities.",
      [("Metrics", ["Order frequency per MTC", "Refund cost per order", "Complaint rate", "CSAT after a claim"]), ("Guardrails", "Fraud rate under 1% of claims"), ("Exit gate", "Statistically significant frequency lift")]),
    stage("Launch", "later", "Roll out with a clear promise in the app and in marketing.",
      [("Moment", "Before IPL season ordering peaks"), ("Channels", ["Menu badge", "Push", "Order tracking screen"])]),
    stage("Deliver", "later", "Run and improve.",
      [("Ops", ["Restaurant packaging scores", "Refund cost charged back to repeat offenders"]), ("Review", "Monthly trust dashboard")]),
    stage("Retire", "later", "Decide what to sunset so the app stays focused.",
      [("Candidates", ["Fee lines merged into one all-in price", "Low-use add-on programmes"]), ("Criteria", "Low use and loss-making")])]),
   blk("plc", span=2, title="Eternal portfolio on the product life cycle", sub="Placement is analyst judgement from reported growth; hover a dot for the move", cls="C", items=[
    {"name": "Food delivery", "short": "Food", "stage": "Maturity", "note": "NOV +21.5%, 5.5% margin", "move": "Defend with trust", "cls": "C"},
    {"name": "Blinkit", "short": "Blinkit", "stage": "Growth", "note": "NOV +79.3%, 2,751 stores", "move": "Scale to profit", "cls": "V"},
    {"name": "District (going out)", "short": "District", "stage": "Introduction", "note": "EBITDA −₹64 Cr", "move": "Prove unit economics", "cls": "V"},
    {"name": "Hyperpure (B2B supplies)", "short": "Hyperpure", "stage": "Maturity", "t": 0.3, "note": "Revenue ₹1,154 Cr", "move": "Serve restaurants, low margin", "cls": "V"},
    {"name": "Zomato Gold", "short": "Gold", "stage": "Growth", "t": 0.7, "note": "Loyalty, frequency", "move": "Tie to the promise", "cls": "H"}])]},
 {"id": "pm-upstream", "group": "Product management", "label": "Portfolio & Upstream Strategy", "status": "ready",
  "intro": "Vision, portfolio fit and the strategic choices that frame Phase 5.",
  "blocks": [
   blk("text", title="Vision and value alignment", cls="V", quote="Speed won the first decade. Trust decides the next one.", items=[
     it("Mission:", "“Better food for more people” (Zomato).", "V"),
     it("Group:", "Eternal funds Blinkit's growth from food's profit.", "V"),
     it("Trust:", "every product decision should make the total price and the outcome predictable.", "H")]),
   blk("table", title="Portfolio map and fit", cls="C", search=False, cols=[{"key": "label", "label": "Line"}, {"key": "role", "label": "Role"}, {"key": "signal", "label": "Latest signal"}, {"key": "fit", "label": "Fit"}], rows=[
     {"label": "Food delivery", "role": "Cash engine", "signal": "₹627 Cr EBITDA", "fit": "High"},
     {"label": "Blinkit", "role": "Growth engine", "signal": "1.83x food NOV", "fit": "High"},
     {"label": "District", "role": "Bet", "signal": "Loss-making", "fit": "Medium"},
     {"label": "Hyperpure", "role": "Restaurant supply", "signal": "Small EBITDA", "fit": "Medium"}]),
   blk("cards", span=2, title="Concept directions", cls="H", sub="Each states the lever, the evidence and the risk; selection happens in Phase 5", cards=[
     card(C, "All-in price plus arrives-right or fixed promise.", tag="Working concept · trust", bullets=["Lever: frequency and retention", "Evidence: LocalCircles price and quality data", "Risk: refund cost and fraud"]),
     card("Packaging scorecard", "Rate restaurants on spill and temperature; nudge better packaging.", tag="Quality", bullets=["Lever: fewer bad orders", "Evidence: 27% of issues are packaging", "Risk: restaurant pushback"]),
     card("Restaurant retention kit", "Lower effective commission for top-rated partners.", tag="Supply defence", bullets=["Lever: keep restaurants from Ownly/ONDC", "Evidence: Ownly ~20k restaurants", "Risk: take rate"])]),
   blk("cards", span=2, title="Strategic choices: what to build and what not to", cls="H", min=260, cards=[
     card("Build: all-in price", "Mostly a display and policy change.", tag="Build now", status="now"),
     card("Fix: refund flow", "Photo claim, instant decision for small amounts.", tag="Fix", status="now"),
     card("Don't build: another ordering chatbot", "Voice and AI ordering pilots already exist (Jul 2026).", tag="Avoid", status="later"),
     card("Don't raise fees again", "Fee trust is the weakest point.", tag="Avoid", status="later")])]},
 {"id": "pm-downstream", "group": "Product management", "label": "Downstream: GTM, Sales & Ops", "status": "ready",
  "intro": "How the working concept would reach customers and restaurants.",
  "blocks": [
   blk("cards", span=2, title="Go-to-market, sales and delivery", cls="H", cards=[
     card("Positioning", "'The price you see is the price you pay. Wrong order? Fixed in minutes.'"),
     card("Launch moment", "IPL season and festive weekends: high volume, high complaint risk."),
     card("Restaurants", "Top-rated partners first; refund cost charged back to repeat offenders."),
     card("Channels", "Menu badge, cart screen, push, social with Zomato's witty voice."),
     card("Delivery", "Sealed bags and temperature checks on long-distance orders."),
     card("Support", "Photo claim in two taps; human agent for disputes.")]),
   blk("cards", span=2, title="Life-cycle playbooks", cls="H", min=240, cards=[
     card("Growth", "Blinkit, Gold", status="now", bullets=["Store density", "Gold tied to the promise"], metric="Contribution margin"),
     card("Maturity", "Food delivery", status="next", bullets=["Defend with trust", "Cut bad-order cost"], metric="Orders per MTC"),
     card("Decline", "Overlapping fee lines, low-use features", status="later", bullets=["Merge into all-in price"], metric="Complaint rate")]),
   blk("table", title="Launch metrics", cls="H", search=False, span=2, cols=[{"key": "label", "label": "Metric"}, {"key": "t", "label": "Target (proposed)"}, {"key": "w", "label": "Why"}], rows=[
     {"label": "Orders per MTC per month", "t": "+3% in test cities", "w": "Trust should raise frequency"},
     {"label": "Refund cost per order", "t": "≤ ₹2", "w": "Must stay below the margin gain"},
     {"label": "Claim decision time", "t": "< 2 min for 90%", "w": "The promise is speed"},
     {"label": "Price complaints", "t": "−30%", "w": "All-in price removes surprises"}])]},
 {"id": "pm-systems", "group": "Product management", "label": "Internal & External Products", "status": "ready",
  "intro": "Internal tools (HRIS, CRM, ERP) and the external products Eternal sells.",
  "blocks": [
   blk("cards", span=2, title="Internal products: HRIS, CRM, ERP", cls="H", sub="Where internal tooling would lift profit or speed", min=240, cards=[
     card("HRIS and fleet", "Large delivery partner fleet across food and Blinkit.", tag="People + fleet", bullets=["Opportunity: safety, earnings transparency", "Measure: partner churn"]),
     card("Restaurant CRM", "Partner health, ratings, packaging scores.", tag="Partner success", bullets=["Opportunity: one quality score linked to the promise", "Measure: bad-order rate by restaurant"]),
     card("ERP and finance", "Refund liability and chargebacks.", tag="Finance", bullets=["Opportunity: real-time refund cost tracking", "Measure: refund cost per order"])]),
   blk("cards", span=2, title="External products", cls="V", min=240, cards=[
     card("Consumer apps", "Food ordering and dining out", "V", tag="Digital", bullets=["Zomato app", "District", "Zomato Gold"]),
     card("Quick commerce", "10-minute groceries and more", "V", tag="Goods", bullets=["Blinkit"]),
     card("B2B", "Supplies for restaurants", "V", tag="B2B", bullets=["Hyperpure", "Restaurant ads"])])]},
 {"id": "pm-voc", "group": "Product management", "label": "Voice of Customer & Research", "status": "ready",
  "intro": "What desk research says now, and the plan to replace hypotheses with primary research.",
  "blocks": [
   blk("text", title="Voice of customer (desk research)", cls="C", quote="I don't know the real total until checkout, and if the food arrives wrong, getting it fixed is a fight.", items=[
     it("Price:", "87% want both app and restaurant prices shown.", "V"),
     it("Quality:", "56% got damaged or poor food in the past year.", "V"),
     it("Discounts:", "45% say discounts gave little benefit.", "V")]),
   blk("table", title="Assumptions to test", cls="H", search=False, span=2, sub="Each assumption, how it is tested, and what would kill it", cols=[{"key": "label", "label": "Assumption"}, {"key": "test", "label": "Test"}, {"key": "kill", "label": "Kill signal"}], rows=[
     {"label": "Price surprise reduces frequency", "test": "Survey + cohort analysis", "kill": "No link to frequency"},
     {"label": "Users trust photo refunds", "test": "Prototype test, n=12", "kill": "Users still escalate"},
     {"label": "Refund cost stays below margin gain", "test": "Pilot in two cities", "kill": "Cost > ₹2/order"}]),
   blk("cards", span=2, title="Primary research plan", cls="H", sub="Ready to run; results will replace hypotheses here", cards=[
     card("Survey", "In-app and panel.", tag="n ≥ 400", bullets=["Price trust", "Bad-order experience"]),
     card("Interviews", "Metro and Tier 2 users.", tag="n = 12", bullets=["Last bad order", "Refund story"]),
     card("Review mining", "Play Store and X.", tag="10k reviews", bullets=["Complaint themes"]),
     card("Restaurant interviews", "Partners and leavers.", tag="n = 8", bullets=["Commission pain", "Packaging cost"])])]},
 {"id": "pm-brief", "group": "Product management", "label": "Roadmap Brief & Risk", "status": "ready",
  "intro": f"A one-page brief for {C} (hypothesis), its risks and what we monitor.",
  "blocks": [
   blk("cards", span=2, title=f"Product brief: {C} (hypothesis)", cls="H", min=260, cards=[
     card("What it is", "All-in price on the menu, plus fix-or-refund in minutes for wrong, spilled or cold orders."),
     card("Why it matters", "Food funds Eternal; trust protects frequency without more fees."),
     card("For whom", "Weekday regulars and family orderers (see personas)."),
     card("How it launches", "Two-city pilot, then nationwide with Gold."),
     card("When", "Research Q1 2027, Phase 5 decision, pilot Q2-Q3 2027 (proposed).")]),
   blk("table", title="Risk register", cls="H", search=False, span=2, cols=[{"key": "label", "label": "Risk"}, {"key": "l", "label": "Likelihood"}, {"key": "i", "label": "Impact"}, {"key": "m", "label": "Mitigation"}], rows=[
     {"label": "Refund fraud", "l": "Medium", "i": "High", "m": "Image checks, account limits"},
     {"label": "All-in price looks more expensive", "l": "Medium", "i": "Medium", "m": "Show savings vs fee lines"},
     {"label": "Restaurants resist chargebacks", "l": "High", "i": "Medium", "m": "Only repeat offenders; packaging support"},
     {"label": "Group focus on Blinkit", "l": "High", "i": "Medium", "m": "Frame as margin protection"}]),
   blk("cards", span=2, title="Competition monitoring", cls="C", sub="What we watch, and what would change the plan", min=220, cards=[
     card("Swiggy", "Fees, Bolt, Instamart moves.", "C", tag="Weekly"),
     card("Restaurant-owned apps", "Ownly and ONDC restaurant count.", "C", tag="Monthly"),
     card("Rapido", "Food delivery pilot scale.", "C", tag="Monthly"),
     card("Regulators", "Hidden-fee and CCI rulings.", "C", tag="As needed")])]},
 {"id": "pm-personas", "group": "Product management", "label": "Customer Personas", "status": "ready",
  "intro": "Proto-personas from desk research. Primary research has not been run.",
  "blocks": [blk("personas", span=2, title="Zomato personas", cls="H", personas=[
    {"name": "Karan Mehta", "segment": "Metro weekday regular", "age": "29", "location": "Gurugram", "occupation": "Consultant", "income": "₹22 LPA",
     "quote": "The menu said ₹349. Checkout said ₹431.", "personality": ["Busy", "Habitual", "Fee-aware"], "goals": ["Reliable dinner after work", "Know the total upfront"],
     "dreams": "Cook more, order less", "skill": 5, "skillLabel": "Power user", "frustrations": ["Late fee lines", "Cold food on long routes"],
     "channels": ["Zomato app", "X", "Instagram"], "features": ["All-in price", "Gold"], "satisfaction": ["Price as shown", "Hot food"], "build": ["All-in price"], "cls": "H", "basis": "Desk research proto-persona"},
    {"name": "Sunita Rao", "segment": "Family weekend orderer", "age": "41", "location": "Hyderabad", "occupation": "School administrator", "income": "₹12 LPA",
     "quote": "One biryani missing and the bot offered ₹40.", "personality": ["Careful", "Value-driven", "Loyal if treated well"], "goals": ["Big orders that arrive complete"],
     "dreams": "Stress-free family Sundays", "skill": 3, "skillLabel": "Regular user", "frustrations": ["Missing items", "Hard refunds"],
     "channels": ["WhatsApp", "Zomato app"], "features": ["Photo claim", "Instant fix"], "satisfaction": ["Complete order", "Quick refund"], "build": ["Arrives-right promise"], "cls": "H", "basis": "Desk research proto-persona"},
    {"name": "Aditya Singh", "segment": "Student, Tier 2 city", "age": "20", "location": "Indore", "occupation": "Engineering student", "income": "Allowance ₹8k/month",
     "quote": "The 50% off never seems to make it cheaper.", "personality": ["Price-hunting", "Social", "Impulsive"], "goals": ["Cheap late-night food"],
     "dreams": "First job in Bengaluru", "skill": 4, "skillLabel": "Confident", "frustrations": ["Discounts that don't add up", "Small-order fee"],
     "channels": ["Instagram", "YouTube", "Zomato app"], "features": ["Honest deals", "All-in price"], "satisfaction": ["Clear savings"], "build": ["Honest discount display"], "cls": "H", "basis": "Desk research proto-persona"}])]}]

hdr = "// Zomato base dashboard data (generated). V verified, C calculated, S simulated, H hypothesis, O opinion.\n"
os.makedirs("out", exist_ok=True)
open("out/ZomatoData.tsx", "w").write(hdr + "export const ZOMATO: any = " + json.dumps(DATA, ensure_ascii=False, indent=1) + "\n")
open("out/ZomatoPM.tsx", "w").write("// Product-management lifecycle tabs for Zomato (generated). V verified, C calculated, S simulated, H hypothesis.\n// Independent case study by Priya Garg. Not affiliated with Zomato or Eternal Ltd. Proto-personas and the working concept are hypotheses from desk research until primary research and Phase 5 are run.\nexport const ZOMATO_PM: any[] = " + json.dumps(PM, ensure_ascii=False, indent=1) + "\n")
print("ok")
