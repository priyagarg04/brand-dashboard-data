import json, os
INC="Myntra FY26 RoC filing via Inc42 (24 Oct 2026)"
BS="Business Standard (15 Oct 2026)"
FY="Fynd Festive Report 2026 via Business Today (6 Nov 2026)"
CX="CXOToday (17 Jul 2026)"
WB="Myntra workbook Phases 1-4 (Notion, Dec 2026)"
U="10 Dec 2026"
def kpi(label,value,cls="V",note=None,tone=None,source=INC):
    d={"label":label,"cls":cls,"value":value,"source":source}
    if note:d["note"]=note
    if tone:d["tone"]=tone
    return d
def tbl(title,cols,rows,cls="V",source=WB,span=None,**kw):
    d={"type":"table","title":title,"cls":cls,"search":False,"cols":[{"key":k,"label":l} for k,l in cols],"rows":rows,"source":source,"updated":U}
    if span:d["span"]=span
    d.update(kw);return d
def bars(title,rows,unit,cls="V",source=INC,**kw):
    d={"type":"bars","title":title,"cls":cls,"rows":[{"label":a,"value":b} for a,b in rows],"unit":unit,"source":source,"updated":U};d.update(kw);return d
def text(title,items=None,cls="V",source=WB,**kw):
    d={"type":"text","title":title,"cls":cls,"source":source,"updated":U}
    if items:d["items"]=[{"head":h,"body":b,"cls":c} for h,b,c in items]
    d.update(kw);return d
def planned(tid,label,what):
    return {"id":tid,"label":label,"status":"planned","intro":what,"blocks":[{"type":"planned","title":"Planned for Phases 5-12","text":what+" This tab fills in after Priya reviews Phases 1-4."}]}

F="'Assistant', system-ui, sans-serif"
theme={
 "fontImport":"https://fonts.googleapis.com/css2?family=Assistant:wght@400;600;700;800&display=swap",
 "headFont":F,"bodyFont":F,
 "colors":{"cream":"#F5F5F6","paper":"#FFFFFF","sand":"#EAEAEC","forest":"#282C3F","deep":"#1B1E2B","terra":"#FF3F6C","terraL":"#FF9DB3","sage":"#535766","rule":"#E3E3E6","calc":"#7E818C","faint":"#FFEFF3","heatRgb":"255,63,108","side":"#282C3F"},
 "palette":["#FF3F6C","#282C3F","#FF905A","#14CDA8","#94969F","#FF9DB3","#535766","#F16565"],
 "wordmark":{"text":"Myntra","font":F,"weight":800,"italic":False,"upper":False,"tracking":"-0.01em","sideColor":"#FF3F6C","bg":"#FFFFFF","color":"#FF3F6C","size":46},
 "tagline":"India's fashion destination, now paid to be seen","sideAccent":"#FF3F6C",
 "swatches":[{"name":"Myntra Pink","hex":"#FF3F6C"},{"name":"Logo Orange","hex":"#FF905A"},{"name":"Ink","hex":"#282C3F"},{"name":"Slate","hex":"#535766"},{"name":"Offer Green","hex":"#14CDA8"},{"name":"Page Grey","hex":"#F5F5F6"}],
 "type":[{"role":"Headlines","css":F,"weight":800,"size":30,"sample":"End of Reason Sale","note":"Assistant is the free Google font used on Myntra's website."},
         {"role":"Body","css":F,"weight":400,"size":16,"sample":"Easy 14 day return & exchange","note":"Same family for UI text."}],
 "identity":["Logo: the 'M' mark in an orange-to-pink gradient beside the Myntra wordmark.","Colour: Myntra pink for actions and offers on white and light grey, dark ink text.","Voice: young, trend-first, festive ('Go Fashion').","Hex values are approximations from Myntra's public site and app, not official specifications."]}

overview={"id":"overview","label":"Executive Overview","status":"ready",
 "intro":"Myntra is India's leading branded fashion marketplace and part of the Flipkart group. In FY26 it swung from a ₹546 Cr profit to a ₹582 Cr loss while ad revenue grew 35%. Demand is strong (customers +30% in 2026, about half Gen Z), but its share of festive orders is slipping. Phases 1-4 point to one customer problem: shoppers can't be sure an item will fit or match the photo, and returns are a hassle.",
 "blocks":[
  {"type":"brandkit","span":2,"title":"Brand kit","sub":"Colours and type approximated from public brand touchpoints","cls":"C","source":"Public website and app (Dec 2026)","updated":U},
  {"type":"kpis","items":[
    kpi("Operating revenue FY26","₹5,242.5 Cr",note="−13.5% YoY",tone="bad"),
    kpi("Net result FY26","−₹581.8 Cr",note="FY25: +₹546.3 Cr",tone="bad"),
    kpi("Revenue ex-logistics","₹4,123.3 Cr","C",note="+12.3% YoY",tone="good",source="Open Magazine / Entrackr (21 Oct 2026)"),
    kpi("Ad revenue share","23.6%","C",note="FY25: 15.1%"),
    kpi("Marketing / revenue","44.4%","C",note="₹2,326.5 Cr",tone="bad"),
    kpi("Customer growth 2026","+30%",note="orders +30% YoY",tone="good",source=BS),
    kpi("Gen Z share of customers","~50%",source=BS),
    kpi("Festive fashion order share","40.4%",note="Fynd 65-brand sample",source=FY)]},
  text("Key findings (Phases 1-4)",[
    ("Ads over commissions:","advertising grew 35% to ₹1,236 Cr while marketplace revenue grew 3%. Ads now pay for about half of Myntra's own marketing.","C"),
    ("Bought growth:","marketing reached 44% of revenue in the year Myntra lost ₹582 Cr.","C"),
    ("Share slipping:","Myntra and Flipkart fell from 89% to 76.8% of festive fashion orders while average discounts rose from 34% to 46%.","V"),
    ("AI already shipped:","size recommendations cover ~85% of apparel; a shopping assistant (Maya) and personalised search exist.","V"),
    ("Hidden cost:","Myntra doesn't publish its return rate; Indian fashion returns run 17-25% and reverse logistics costs 5-7% of order value.","V")],
    quote="I can't be sure what arrives will fit and look like the photo, and if it doesn't, getting my money back is a hassle."),
  text("Executive recommendation (pre-Phase 5)",cls="H",paras=[
    "The opportunity space is confidence before purchase and trust after it: right size first time, and predictable refunds.",
    "Fix return trust first without AI (refund clock, pickup guarantee, clear seal-tag rules). Use AI only for personal fit built on a shopper's own keep/return history.",
    "Do not build another shopping chatbot: Maya already exists. Primary research (survey n≈300, 10 interviews) is designed but not yet run."])]}

market={"id":"market","label":"Market Intelligence","status":"ready",
 "intro":"India online fashion is about a $20B market (2025 estimate) growing ~20% a year, yet still only ~15% of all fashion. Growth is strongest in Tier 2/3 and in value price points under ₹800. Market sizes are third-party or our calculations and are labelled.",
 "blocks":[
  {"type":"kpis","items":[
    kpi("India fashion market","~$93B","C",note="2023 → ~$200B by 2030",source="Redseer (May 2024)"),
    kpi("Online share of fashion","~15%",source="Redseer; Business Standard (Oct 2026)"),
    kpi("TAM: online fashion 2025","~$20B","C",note="our calc from Redseer",source=WB),
    kpi("Online fashion 2030","~$50B","C",source=WB),
    kpi("SAM: mid-to-premium","~$11B","H",note="assumes ~55% above ₹800 ASP",source=WB),
    kpi("SOM: Myntra","~12-15%","H",note="implied GMV $2.4-3.0B",source=WB),
    kpi("India e-retail GMV 2025","$65-66B","C",note="→ $170-180B by 2030",source="Bain, How India Shops Online (Apr 2026)"),
    kpi("Online shoppers","290-300M",note="Gen Z 40-45%",source="Bain (Apr 2026)")]},
  {"type":"xy","kind":"column","title":"Online fashion GMV, India (estimate)","cls":"C","sub":"USD billions","labels":["2023","2025","2030"],
   "series":[{"name":"Online fashion GMV","values":[14,20,50]}],"prefix":"$","unit":"B","digits":0,"source":"Redseer (May 2024); our calculation","updated":U,
   "method":"2023 = $93B × 15%; 2025 at Redseer's 20% online CAGR; 2030 = 2023 + Redseer's +$36B incremental."},
  bars("TAM → SAM → SOM (2025, USD B)",[("TAM: online fashion",20),("SAM: mid-to-premium",11),("SOM: Myntra implied GMV",2.7)],"$B",cls="H",source=WB,method="SAM and SOM are hypotheses; Myntra does not disclose GMV."),
  tbl("Trends that matter",[("label","Trend"),("v","Evidence"),("s","Source")],[
    {"label":"Tier 2 rising","v":"Tier II ~35% of festive fashion orders (from 19%)","s":"Fynd, Nov 2026"},
    {"label":"Premium concentrates value","v":"Orders >₹3,000: 11.8% of orders, 41%+ of value","s":"Fynd, Nov 2026"},
    {"label":"Discount war","v":"Average festive discount 34% → 46%","s":"Fynd, Nov 2026"},
    {"label":"Value fashion wins volume","v":"Fastest growth below ₹800 ASP; Meesho NMV +39%","s":"Redseer Feb 2026; Meesho FY26"},
    {"label":"Quick commerce","v":"$10-11B GMV, ~2x a year, 85-90% essentials","s":"Bain, Apr 2026"},
    {"label":"AI discovery","v":"160M+ ChatGPT users in India","s":"Bain, Apr 2026"}],span=2)]}

competitors={"id":"competitors","label":"Competitor Analysis","status":"ready",
 "intro":"Myntra still leads branded online fashion, but the Flipkart group lost about 12 points of festive share in a year as AJIO, Amazon, JioMart, Nykaa and Tata CLiQ gained. Facts are public; the grouping is analyst judgement.",
 "blocks":[
  bars("Festive 2026 fashion order share",[("Myntra",40.4),("Flipkart",36.4),("AJIO",7.3),("Amazon",5.5),("JioMart",3.8),("Nykaa",2.9),("Tata CLiQ",2.3)],"%",source=FY,limits="Based on 65+ brands across 8 marketplaces, not the full market."),
  bars("Quick-fashion startup funding (latest rounds)",[("Slikk",10),("KNOT",5),("Zilo",4.5)],"$M",source="Entrepreneur India; YourStory; Inc42 (2025)"),
  tbl("Competitor benchmarks",[("label","Competitor"),("pos","Positioning"),("signal","Latest public signal"),("t","Threat")],[
    {"label":"Flipkart Fashion","pos":"Sibling, mass and value","signal":"36.4% festive share","t":"Cannibalisation"},
    {"label":"AJIO (Reliance)","pos":"Branded + private label","signal":"7.3% festive share; not split out of Reliance Retail","t":"Medium-high"},
    {"label":"Nykaa Fashion","pos":"Curated premium","signal":"GMV ₹4,900 Cr+ FY26 (+30%), EBITDA +0.1% Q1 FY27","t":"Medium"},
    {"label":"Meesho","pos":"Value, Tier 2+","signal":"NMV ₹41,560 Cr (+39%), 264M users (all categories)","t":"High for volume"},
    {"label":"Amazon Fashion","pos":"Everything store","signal":"5.5% festive share","t":"Medium"},
    {"label":"Slikk / KNOT / Zilo","pos":"60-min fashion","signal":"$4.5-10M rounds","t":"Low now, sets expectations"}],span=2,source="Fynd (Nov 2026); The Ken (Aug 2026); Meesho FY26 results; startup funding news"),
  tbl("Myntra AI and digital stack (public)",[("label","Capability"),("what","What it does"),("m","Public metric")],[
    {"label":"Size & Fit Intelligence","what":"Size recs with explanations; drape view rolling out","m":"~85% of eligible apparel, <2s"},
    {"label":"Personalised search","what":"Personal ranking","m":"90% of MAU"},
    {"label":"Maya","what":"Conversational shopping assistant","m":"n/a"},
    {"label":"Meera","what":"Support bot","m":"30%+ of standard queries"},
    {"label":"Seller Growth Hub","what":"AI seller onboarding","m":"15 days → <2 days"},
    {"label":"Catalogue GenAI","what":"Product videos, attributes","m":"400-600 videos/day"},
    {"label":"Creator commerce","what":"Glam Clan, GlamStream","m":"10%+ of revenue; 3.5M shopper-creators"}],span=2,source=CX+"; Social Samosa (13 Nov 2025)"),
  {"type":"swot","title":"Myntra SWOT","cls":"H","span":2,
   "s":["#1 branded online fashion (40.4% festive orders, sample)","~50% Gen Z base; 30,000+ brands","₹1,236 Cr ad business"],
   "w":["Loss of ₹582 Cr; marketing 44% of revenue","GMV and return rate undisclosed","Return and support complaints in reviews"],
   "o":["Beauty growing ~2x market","Tier 2/3 (70%+ of new customers)","Personal fit and return trust"],
   "t":["AJIO, Nykaa Fashion, Meesho, Amazon gaining","Discounts rising to 46%","Walmart push for FY27 EBITDA breakeven"],
   "source":"Phase 1 and 3 pages (Notion, Dec 2026)","method":"Facts are public data; the grouping is analyst judgement."}]}

customers={"id":"customers","label":"Customer Analytics","status":"partial",
 "intro":"Desk evidence only. The survey (n≈300) and 10 interviews are designed but not yet run, so personas and pain scores are hypotheses.",
 "blocks":[
  {"type":"kpis","items":[
    kpi("App Store rating","4.7",note="1.5M ratings",source="Apple App Store IN (Nov 2026)"),
    kpi("Google Play rating","4.54",note="from 4.62 over the year",tone="bad",source="AppGoblin tracker (Nov 2026)"),
    kpi("Fashion return rate (India)","17%",note="Jun 2026; 20-25% typical",source="Unicommerce via ClickPost (2026)"),
    kpi("Reverse logistics cost","5-7%",note="of order value",source="Unicommerce (Apr 2026)"),
    kpi("All returns processed OK","33%",note="n=56k, festive 2025",tone="bad",source="LocalCircles (Oct 2025)"),
    kpi("Non-metro share of new customers","70%+",note="2025",source="ANI via Tribune (Dec 2025)")]},
  bars("Pain point scores (hypothesis, 1-5)",[("Size & fit uncertainty",4.5),("Return / refund friction",4.4),("Item differs from photo",4.2),("Reaching a human in support",3.8),("Choice overload",3.4),("Fee & discount opacity",3.0),("Need it today",2.8)],"score",cls="H",source="Phase 4 desk synthesis (Notion, Dec 2026)",method="Analyst scores from app reviews, LocalCircles and Unicommerce; to be replaced by survey data."),
  {"type":"heatmap","title":"Journey doubt curve (hypothesis)","cls":"H","span":2,"rowHead":"Stage","cols":["Doubt (1-3)"],
   "rowLabels":["Discover (feed, creators)","Pick a size","Checkout","Delivery","Try on","Return pickup","Refund"],"values":[[1],[3],[1],[1],[2],[3],[3]],
   "method":"Hypothesised scores from the Phase 4 journey map."},
  text("Core problem and opportunity space",[
    ("Core problem:","shoppers can't be sure an item will fit or match the photo, and returns are a hassle.","H"),
    ("Opportunity:","right size first time, and refunds you can predict.","H"),
    ("Non-AI first:","refund clock, pickup guarantee and clear seal-tag rules.","H"),
    ("Not this:","another shopping chatbot (Maya already exists).","C")],cls="H")]}

financial={"id":"financial","label":"Financial Model","status":"partial",
 "intro":"Reported financials for Myntra Designs Pvt Ltd from its RoC filing (via Inc42, Oct 2026). GMV is not disclosed. The business case for a new product arrives in Phase 6.",
 "blocks":[
  {"type":"xy","kind":"column","title":"Revenue and net result","cls":"V","sub":"₹ Cr","labels":["FY25","FY26"],
   "series":[{"name":"Operating revenue","values":[6063.8,5242.5]},{"name":"Net result","values":[546.3,-581.8]}],"prefix":"₹","unit":" Cr","digits":0,"source":INC,"updated":U},
  {"type":"xy","kind":"column","title":"Revenue mix","cls":"V","sub":"₹ Cr","labels":["FY25","FY26"],
   "series":[{"name":"Marketplace & collection","values":[2580.2,2657.3]},{"name":"Advertising","values":[914.5,1236.4]},{"name":"Logistics & shipping","values":[2390.5,1119.2]}],"prefix":"₹","unit":" Cr","digits":0,"source":INC,"updated":U,
   "limits":"Logistics revenue halved without a stated reason; likely a billing or accounting change (hypothesis)."},
  bars("FY26 costs as % of revenue",[("Marketing",44.4),("Direct (logistics + gateway)",35.1),("Employees",14.8)],"%",cls="C",source=INC,method="Each cost ÷ operating revenue ₹5,242.5 Cr."),
  tbl("FY26 P&L detail",[("label","Line"),("fy25","FY25"),("fy26","FY26"),("ch","Change")],[
    {"label":"Operating revenue","fy25":"₹6,063.8 Cr","fy26":"₹5,242.5 Cr","ch":"−13.5%"},
    {"label":"Advertising revenue","fy25":"₹914.5 Cr","fy26":"₹1,236.4 Cr","ch":"+35.2%"},
    {"label":"Marketing spend","fy25":"₹2,105.3 Cr","fy26":"₹2,326.5 Cr","ch":"+10.5%"},
    {"label":"Employee costs","fy25":"₹748.8 Cr","fy26":"₹776.9 Cr","ch":"+3.8%"},
    {"label":"Total expenses","fy25":"₹5,726 Cr","fy26":"₹5,757.7 Cr","ch":"+0.6%"},
    {"label":"Net result","fy25":"+₹546.3 Cr","fy26":"−₹581.8 Cr","ch":"−₹1,128 Cr"},
    {"label":"Implied GMV (hypothesis)","fy25":"n/a","fy26":"₹21-26k Cr","ch":"not disclosed"}],source=INC,span=2,limits="FY25 profit is ₹548.3 Cr in some reports. Implied GMV assumes 20-25% total monetisation.")]}

autopsy={"id":"autopsy","label":"Brand Autopsy","status":"ready","intro":"Priya's opinionated verdict, from the full Brand Autopsy in Notion.",
 "blocks":[
  text("Verdict and hot takes",[
    ("Moat:","3/5: two-sided network of 30,000+ brands and 80M peak MAU, but zero switching cost for shoppers.","O"),
    ("Hot take:","Myntra is an ad company that happens to ship clothes: ads +35%, commissions +3%.","O"),
    ("Hot take:","₹44 of marketing for every ₹100 of revenue, in a loss year, is renting growth, not building it.","O"),
    ("Hot take:","Another AI chatbot won't fix fashion; the pain is the refund, not the recommendation.","O"),
    ("UAmore relevance:","★★★★☆: Myntra Beauty is a live paid shelf for a ₹599 body mist; keep the customer relationship on your own channels.","O")],cls="O",span=2,
    quote="6.7 / 10. Owns India's young fashion attention; now has to earn their trust.",source="Brand Autopsy (Notion, Dec 2026)"),
  bars("Autopsy scorecard",[("Brand clarity",8),("Innovation",7),("Marketing",7),("Business model",6),("Moat",6),("Scalability",7),("Execution",6)],"/10",cls="O",source="Brand Autopsy (Notion, Dec 2026)")]}

DATA={"name":"Myntra","focus":"Fashion and beauty e-commerce marketplace, retail media and quick fashion (Flipkart group)","accent":"#FF3F6C","theme":theme,"asOf":U,
 "entities":["Myntra","Flipkart","AJIO","Nykaa Fashion","Meesho","Amazon Fashion","Slikk","KNOT"],
 "disclosure":"Independent case study by Priya Garg. Not affiliated with, endorsed by or based on confidential information from Myntra, Flipkart or Walmart. Figures marked Verified come from public sources named under each chart. No AI backend is connected to this dashboard; nothing here is AI-generated at runtime.",
 "tabs":[overview,market,competitors,customers,
   planned("strategy","Product Strategy","Opportunity scoring and the product pick (Phases 5-6)."),
   planned("roadmap","Product Roadmap","PRD, RICE backlog and phased roadmap (Phase 7)."),
   planned("ai","AI Architecture","Architecture, evals and responsible-AI guardrails, only where AI adds value (Phase 8)."),
   financial,
   planned("analytics","Product Analytics","North Star, KPI tree and experiment design (Phase 11)."),
   planned("recs","Recommendations","Executive recommendations and trade-offs (Phase 12)."),
   autopsy]}
out=os.path.join(os.path.dirname(__file__),"..","MyntraData.tsx.txt")
open(out,"w").write("// Myntra dashboard data (generated). V verified, C calculated, S simulated, H hypothesis, O opinion.\n// Source: Myntra Product Intelligence Workbook in Notion (Phases 1-4, Data Register) and Myntra Brand Autopsy (Dec 2026).\nexport const MYNTRA: any = "+json.dumps(DATA,ensure_ascii=False,indent=1)+"\n")
print("ok")
