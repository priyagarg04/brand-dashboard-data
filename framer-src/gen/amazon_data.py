import json
SRC_10K="Amazon FY2025 Form 10-K (Feb 2026)"
SRC_Q3="Amazon Q3 2026 earnings release (Oct 2026)"
SRC_Q="Amazon Q1-Q3 2026 earnings releases"
WB="Amazon workbook Phases 1-4 (Notion, Dec 2026)"
U="10 Dec 2026"
def kpi(label,value,cls="V",note=None,tone=None,source=SRC_Q3):
    d={"label":label,"cls":cls,"value":value,"source":source}
    if note:d["note"]=note
    if tone:d["tone"]=tone
    return d
def tbl(title,cols,rows,cls="V",source=WB,span=None,**kw):
    d={"type":"table","title":title,"cls":cls,"search":False,"cols":[{"key":k,"label":l} for k,l in cols],"rows":rows,"source":source,"updated":U}
    if span:d["span"]=span
    d.update(kw);return d
def bars(title,rows,unit,cls="V",source=SRC_10K,**kw):
    d={"type":"bars","title":title,"cls":cls,"rows":[{"label":a,"value":b} for a,b in rows],"unit":unit,"source":source,"updated":U};d.update(kw);return d
def text(title,items=None,cls="V",source=WB,**kw):
    d={"type":"text","title":title,"cls":cls,"source":source,"updated":U}
    if items:d["items"]=[{"head":h,"body":b,"cls":c} for h,b,c in items]
    d.update(kw);return d
def planned(tid,label,what):
    return {"id":tid,"label":label,"status":"planned","intro":what,"blocks":[{"type":"planned","title":"Planned for Phases 5-12","text":what+" This tab fills in after Priya reviews Phases 1-4."}]}

theme={
 "fontImport":"https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap",
 "headFont":"'Inter', system-ui, sans-serif","bodyFont":"'Inter', system-ui, sans-serif",
 "colors":{"cream":"#F7F8F8","paper":"#FFFFFF","sand":"#EAEDED","forest":"#232F3E","deep":"#131921","terra":"#FF9900","terraL":"#FFC266","sage":"#565959","rule":"#DDE1E1","calc":"#007185","faint":"#FFF4E0","heatRgb":"255,153,0","side":"#131921"},
 "palette":["#FF9900","#232F3E","#007185","#37475A","#C45500","#FFC266","#8D9696","#131921"],
 "wordmark":{"text":"amazon","font":"'Inter', system-ui, sans-serif","weight":800,"italic":False,"upper":False,"tracking":"-0.02em","sideColor":"#FF9900","bg":"#232F3E","color":"#FFFFFF","size":46},
 "tagline":"Earth's most customer-centric company","sideAccent":"#FF9900",
 "swatches":[{"name":"Amazon Orange","hex":"#FF9900"},{"name":"Squid Ink","hex":"#232F3E"},{"name":"Nav Ink","hex":"#131921"},{"name":"Link Teal","hex":"#007185"},{"name":"Slate","hex":"#37475A"},{"name":"Light Grey","hex":"#EAEDED"}],
 "type":[{"role":"Headlines","css":"'Inter', system-ui, sans-serif","weight":800,"size":30,"sample":"Work hard. Have fun. Make history.","note":"Inter is a free lookalike for Amazon Ember, which is licensed."},
         {"role":"Body","css":"'Inter', system-ui, sans-serif","weight":400,"size":16,"sample":"Arrives tomorrow with Prime","note":"Same family for UI text."}],
 "identity":["Logo: lowercase wordmark with the a-to-z smile arrow.","Colour: orange accent on squid-ink navy and white.","Voice: plain, customer-first, utilitarian.","Hex values are approximations from Amazon's public site, not official specifications."]}

overview={"id":"overview","label":"Executive Overview","status":"ready",
 "intro":"Amazon is three businesses sharing one balance sheet: a low-margin store, a high-margin ads machine riding on it, and AWS, which earns most of the profit. Phases 1-4 point to one customer problem: shoppers can't tell whether the first result is best for them or just the one that paid.",
 "blocks":[
  {"type":"brandkit","span":2,"title":"Brand kit","sub":"Colours and type approximated from public brand touchpoints","cls":"C","source":"Public website and app (Dec 2026)","updated":U},
  {"type":"kpis","items":[
    kpi("Net sales FY2025","$716.9B",note="+12% YoY",tone="good",source=SRC_10K),
    kpi("Net sales Q3 2026","$201.9B",note="+12% YoY"),
    kpi("Operating income Q3 2026","$28.1B",note="13.9% margin",tone="good"),
    kpi("AWS revenue Q3 2026","$46.0B",note="+39% YoY",tone="good"),
    kpi("AWS share of operating income","63%","C",note="Q3 2026"),
    kpi("Advertising, trailing 12 months","~$78B","C",note="sum of 4 quarters",source=SRC_Q),
    kpi("Free cash flow, TTM","−$42.4B",note="capex $210.7B",tone="bad"),
    kpi("India loss FY26 (group)","₹2,793 Cr",note="+48% YoY",tone="bad",source="RoC filings via Tofler/Entrackr (Nov 2026)")]},
  text("Key findings (Phases 1-4)",[
    ("Profit engine:","AWS made 63% of Q3 2026 operating income on 23% of sales; the store makes thin margins.","C"),
    ("Ads:","advertising grew from $68.6B (FY25) to ~$78B TTM and is the highest-margin retail line, but growth slowed to +11% in Q3.","C"),
    ("Cash:","TTM capex of $210.7B (mostly AI data centres) pushed free cash flow to −$42.4B.","V"),
    ("Trust gap:","~54% of top-25 search results were sponsored (Checkbook 2024); 88% of shoppers doubt online reviews.","V"),
    ("India:","losses widened 48% in FY26 while Flipkart's MAU lead grew from 9 to 17 points.","V")],
    quote="I can't tell whether the product Amazon shows me first is the best one for me or just the one that paid."),
  text("Executive recommendation (pre-Phase 5)",cls="H",paras=[
    "The opportunity space is confident, ad-transparent decisions: help shoppers trust the first result without breaking the ads engine.",
    "Do not build another shopping chatbot: Alexa for Shopping already reaches 400M+ users. In India, the sharper angle is seller fairness and price trust.",
    "Primary research (survey n=400, 12 interviews, ad-load audit) is designed but not yet run, so these are hypotheses."])]}

market={"id":"market","label":"Market Intelligence","status":"ready",
 "intro":"Amazon competes in three very different markets: US e-commerce (leader), India e-retail (challenger) and cloud (leader under pressure). Market sizes come from third-party estimates and are labelled as such.",
 "blocks":[
  {"type":"kpis","items":[
    kpi("US e-commerce market","~$1.2T","V",note="2025",source="US Census / eMarketer (2026)"),
    kpi("Amazon US e-commerce share","35.7%","V",source="eMarketer (2026)"),
    kpi("India e-retail 2025","$65-66B","V",note="→ $170-180B by 2030",source="Bain/Flipkart 'How India Shops Online' (2025)"),
    kpi("India quick commerce","$10-11B","V",source="Industry reports (2026)"),
    kpi("Cloud infra spend per quarter","$168B","V",source="Synergy Research (Q3 2026)"),
    kpi("AWS cloud share","26%","V",note="Azure 19%, Google 16%",source="Synergy Research (Q3 2026)")]},
  bars("Cloud infrastructure share, Q3 2026",[("AWS",26),("Microsoft Azure",19),("Google Cloud",16),("Others",39)],"%",source="Synergy Research (Q3 2026)",cls="V"),
  bars("US e-commerce share, 2025",[("Amazon",35.7),("Walmart",~0 or 10.5),("Shopify merchants (GMV basis)",14)],"%",cls="V",source="eMarketer (2026); Shopify filings",limits="Shopify GMV share is not directly comparable to retailer share."),
  tbl("Market map",[("label","Market"),("size","Size"),("pos","Amazon position"),("s","Source")],[
    {"label":"US e-commerce","size":"~$1.2T (2025)","pos":"#1, 35.7% share","s":"eMarketer 2026"},
    {"label":"India e-retail","size":"$65-66B → $170-180B (2030)","pos":"#2 behind Flipkart","s":"Bain 2025"},
    {"label":"India quick commerce","size":"$10-11B","pos":"Late entrant (Amazon Now, 360 dark stores)","s":"Company / press, May 2026"},
    {"label":"Cloud infrastructure","size":"$168B per quarter","pos":"#1, 26%, share drifting down","s":"Synergy Q3 2026"},
    ],span=2,
    limits="Third-party market sizes vary by method; treat as ranges.")]}
# fix Walmart share placeholder: no verified number in register -> drop
market["blocks"][2]["rows"]=[{"label":"Amazon","value":35.7},{"label":"Shopify merchants (GMV basis)","value":14}]

competitors={"id":"competitors","label":"Competitor Analysis","status":"ready",
 "intro":"Competition differs by arena: Walmart and Temu/Shein in US retail, Flipkart and quick-commerce apps in India, Microsoft and Google in cloud. Facts are public; the grouping is analyst judgement.",
 "blocks":[
  bars("India quick-commerce dark stores",[("Blinkit",2243),("Instamart",1143),("Amazon Now",360)],"stores",source="Company disclosures and press (May-Oct 2026)"),
  bars("India group revenue FY26",[("Flipkart group",145000),("Amazon India group",39144)],"₹ Cr",source="RoC filings via Tofler/Entrackr (Nov 2026)",limits="Different entity structures; indicative only."),
  tbl("Competitor benchmarks",[("label","Competitor"),("arena","Arena"),("signal","Latest signal"),("s","Source")],[
    {"label":"Walmart","arena":"US omnichannel","signal":"US e-commerce +23%, ads +36%","s":"Walmart Q3 FY27"},
    {"label":"Temu / Shein","arena":"Cross-border discount","signal":"Temu US DAU −52% after de minimis end","s":"Sensor Tower 2026"},
    {"label":"Shopify","arena":"Merchant platform","signal":"~14% of US e-commerce GMV","s":"Shopify filings"},
    {"label":"Flipkart","arena":"India e-retail","signal":"MAU lead over Amazon 9 → 17 pts","s":"Data Register, Phase 3"},
    {"label":"Blinkit / Instamart / Zepto","arena":"India quick commerce","signal":"2,243 / 1,143 stores vs Amazon Now 360","s":"Company, 2026"},
    {"label":"Microsoft Azure","arena":"Cloud","signal":"19% share, AI-led growth","s":"Synergy Q3 2026"},
    {"label":"Google Cloud","arena":"Cloud","signal":"16% share","s":"Synergy Q3 2026"}],span=2),
  {"type":"swot","title":"Amazon SWOT","cls":"H","span":2,
   "s":["Logistics network and Prime (~201M US members, est.)","AWS scale and margin (38.7% Q3)","~$78B ads business on first-party intent data"],
   "w":["Store margins thin (Intl 3.7%)","Search crowded with ads; review trust low","India losses widening"],
   "o":["Ad-transparent decision tools","AI infrastructure demand (Bedrock)","India seller tools and fair ranking"],
   "t":["FTC and EU regulation (FTC $2.5B Prime settlement)","Walmart ads + omnichannel","Capex returns on AI (FCF −$42.4B TTM)"],
   "source":"Phase 1 and 3 reports (Notion, Dec 2026)","method":"Facts are public data; the grouping is analyst judgement."}]}

customers={"id":"customers","label":"Customer Analytics","status":"partial",
 "intro":"Desk evidence only. The survey (n=400, US + India), 12 interviews and an ad-load audit are designed but not yet run, so personas and pain scores are hypotheses.",
 "blocks":[
  {"type":"kpis","items":[
    kpi("ACSI score","82","V",source="ACSI Retail 2026"),
    kpi("Top-25 results that are sponsored","~54%","V",source="Consumers' Checkbook (2024)"),
    kpi("Shoppers who doubt online reviews","88%","V",tone="bad",source="Amazon Data Register, Phase 4 (Notion; original survey cited per row)"),
    kpi("Trust AI review summaries","15%","V",tone="bad",source="Amazon Data Register, Phase 4 (Notion; original survey cited per row)"),
    kpi("Trust AI product recommendations","35.4%","V",source="Amazon Data Register, Phase 4 (Notion; original survey cited per row)"),
    kpi("FTC Prime settlement","$2.5B","V",note="Sep 2025",source="FTC (Sep 2025)")]},
  bars("Pain point scores (hypothesis, 1-5)",[("Bought it, later found it wasn't the best",4.5),("Seller ad tax (sellers)",4.3),("Can't trust reviews",4.2),("Listing noise / near-duplicates",3.9),("India: cheaper elsewhere",3.8),("Prime cancellation friction",3.0)],"score",cls="H",source="Phase 4 desk synthesis (Notion, Dec 2026)",method="Analyst scores from desk evidence; to be replaced by survey data."),
  {"type":"heatmap","title":"Journey doubt curve (hypothesis)","cls":"H","span":2,"rowHead":"Stage","cols":["Doubt (1-3)"],
   "rowLabels":["Search","Scan results (ads mixed in)","Compare near-duplicates","Read reviews","Checkout","Post-purchase price check"],"values":[[1],[3],[3],[3],[1],[2]],
   "method":"Hypothesised scores from the Phase 4 journey map."},
  text("Core problem and opportunity space",[
    ("Core problem:","shoppers can't tell whether the first result is best for them or just paid.","H"),
    ("Opportunity:","confident, ad-transparent decisions.","H"),
    ("India angle:","seller fairness and price trust versus Flipkart and quick commerce.","H"),
    ("Not this:","a generic shopping chatbot (already shipped at 400M+ users).","C")],cls="H")]}

financial={"id":"financial","label":"Financial Model","status":"partial",
 "intro":"Reported financials from Amazon's 10-K and 2026 quarterly releases. The business case for a new product arrives in Phase 6.",
 "blocks":[
  {"type":"xy","kind":"column","title":"Net sales and operating income","cls":"V","sub":"USD billions","labels":["FY23","FY24","FY25"],
   "series":[{"name":"Net sales","values":[574.8,638.0,716.9]},{"name":"Operating income","values":[36.9,68.6,80.0]}],"prefix":"$","unit":"B","digits":1,"source":SRC_10K,"updated":U},
  {"type":"xy","title":"2026 quarterly growth (YoY)","cls":"V","labels":["Q1 2026","Q2 2026","Q3 2026"],
   "series":[{"name":"Net sales %","values":[17,20,12]},{"name":"AWS %","values":[28,37,39]}],"unit":"%","source":SRC_Q,"updated":U,
   "limits":"Q3 slowdown is sharp versus Q2; re-check against the 10-Q."},
  bars("Q3 2026 operating margin by segment",[("AWS",38.7),("North America",7.7),("International",3.7)],"%",source=SRC_Q3),
  tbl("FY2025 segments",[("label","Segment"),("rev","Revenue"),("op","Operating income"),("m","Margin")],[
    {"label":"North America","rev":"$426.3B","op":"$29.6B","m":"6.9%"},
    {"label":"International","rev":"$161.9B","op":"$4.7B","m":"2.9%"},
    {"label":"AWS","rev":"$128.7B","op":"$45.6B","m":"35.4%"}],source=SRC_10K,limits="Margins calculated from reported figures."),
  tbl("Cash and capex",[("label","Measure"),("v","Value"),("s","Source")],[
    {"label":"Capex FY2025","v":"$131.8B","s":"10-K"},{"label":"FCF FY2025","v":"$11.2B","s":"10-K"},
    {"label":"Capex TTM Q3 2026","v":"$210.7B","s":"Q3 2026 release"},{"label":"Operating cash flow TTM","v":"$168.3B","s":"Q3 2026 release"},
    {"label":"Free cash flow TTM","v":"−$42.4B","s":"Q3 2026 release"},{"label":"Q4 2026 sales guide","v":"$240-247B","s":"Q3 2026 release"}],source=SRC_Q3,span=2)]}

autopsy={"id":"autopsy","label":"Brand Autopsy","status":"ready","intro":"Priya's opinionated verdict, from the full Brand Autopsy in Notion.",
 "blocks":[
  text("Verdict and hot takes",[
    ("Moat:","5/5: logistics, Prime habit, AWS and first-party ad data reinforce each other.","O"),
    ("Hot take:","Amazon's search page is now an ad marketplace with a store attached; trust is the bill that comes due.","O"),
    ("Hot take:","AWS pays for everything, so retail can afford to stay thin; that's the real moat.","O"),
    ("UAmore relevance:","★★★★☆: marketplace ads and review trust shape how a D2C brand gets found.","O")],cls="O",span=2,
    quote="8.1 / 10. The best-built machine in commerce, now spending its customers' trust to feed the ads engine.",source="Brand Autopsy (Notion, Dec 2026)"),
  bars("Autopsy scorecard",[("Brand",9),("Innovation",8),("Marketing",7),("Business model",9),("Moat",9),("Scalability",8),("Execution",7)],"/10",cls="O",source="Brand Autopsy (Notion, Dec 2026)")]}

DATA={"name":"Amazon","focus":"Global e-commerce, advertising and cloud (with an India lens)","accent":"#FF9900","theme":theme,"asOf":U,
 "entities":["Amazon","Walmart","Flipkart","Temu","Shopify","Microsoft Azure","Google Cloud","Blinkit"],
 "disclosure":"Independent case study by Priya Garg. Not affiliated with, endorsed by or based on confidential information from Amazon.com, Inc. Figures marked Verified come from public sources named under each chart. No AI backend is connected to this dashboard; nothing here is AI-generated at runtime.",
 "tabs":[overview,market,competitors,customers,
   planned("strategy","Product Strategy","Opportunity scoring and the product pick (Phases 5-6)."),
   planned("roadmap","Product Roadmap","PRD, RICE backlog and phased roadmap (Phase 7)."),
   planned("ai","AI Architecture","Architecture, evals and responsible-AI guardrails, only where AI adds value (Phase 8)."),
   financial,
   planned("analytics","Product Analytics","North Star, KPI tree and experiment design (Phase 11)."),
   planned("recs","Recommendations","Executive recommendations and trade-offs (Phase 12)."),
   autopsy]}
open("/home/user/gen/AmazonData.tsx","w").write("// Amazon dashboard data (generated). V verified, C calculated, S simulated, H hypothesis, O opinion.\n// Source: Amazon Product Intelligence Workbook in Notion (Phases 1-4, Data Register) and Amazon Brand Autopsy (Dec 2026).\nexport const AMAZON: any = "+json.dumps(DATA,ensure_ascii=False,indent=1)+"\n")
print("ok")
