import json
U="10 Dec 2026"; WB="Amazon workbook Phases 1-4 (Notion, Dec 2026): Amazon 10-K FY2025, Q1-Q3 2026 releases, industry reports"
def B(**k):
    k.setdefault("source",WB);k.setdefault("updated",U);return k
def card(head,tag,body,bullets,cls="H",status=None):
    d={"head":head,"tag":tag,"body":body,"bullets":bullets,"cls":cls}
    if status:d["status"]=status
    return d
def stage(name,status,what,fields):
    return {"name":name,"status":status,"what":what,"cls":"H","fields":[{"k":k,"v":v} for k,v in fields]}
def tbl(title,cols,rows,cls="H",span=2,**kw):
    return B(type="table",title=title,cls=cls,span=span,search=False,cols=[{"key":a,"label":b} for a,b in cols],rows=rows,**kw)
LEAD="Clear Pick"
PM=[
{"id":"pm-lifecycle","group":"Product management","label":"Product Lifecycle","status":"ready",
 "intro":"End-to-end lifecycle for the working concept, Amazon Clear Pick (a hypothesis until Phase 5 scoring): conceive, plan, develop, test, launch, deliver, retire. Then where each part of Amazon's portfolio sits on the product life cycle.",
 "blocks":[
  B(type="stages",span=2,title="Lifecycle plan: Amazon Clear Pick",sub="Click a stage for activities, owners, exit gate and metrics",cls="H",stages=[
   stage("Conceive","now","Turn the core problem into a concept. Problem: “I can't tell whether the product shown first is the best one for me or just the one that paid.” Concept: Clear Pick: one explained 'best for you' pick per search, ranked without ad spend, with sponsored results clearly grouped. The non-AI foundation ships first: a visible 'Sponsored' grouping and a 'sort by best match, no ads' option.",
     [("Inputs",["Phases 1-4 desk research (done)","~54% of top-25 results sponsored (Checkbook 2024)","88% doubt reviews; 15% trust AI summaries"]),("Concept","Explained, ad-independent pick with clear sponsored grouping"),("Exit gate","Survey: 'can't tell if first result is best' is a top-3 frustration (n≥400, US + India)")]),
   stage("Plan","next","Size the opportunity, test the ads trade-off and write the PRD.",
     [("Sizing","Ads ~$78B TTM (calculated): any ad-load change must be modelled before launch"),("Portfolio fit","Protects Prime habit and conversion; risk to ads yield"),("Artefacts",["PRD","Ad-yield impact model","Ranking-fairness spec"]),("Exit gate","Conversion and return-rate gains offset ad-yield loss in the model")]),
   stage("Develop","next","Build the smallest version that proves trust gains: 1 PM, 1 designer, 6 engineers, 1 applied scientist, 1 policy lead.",
     [("MVP scope",["One Clear Pick card on top 500 query categories","Reasons from structured data: specs, verified reviews, return rate","Sponsored group (non-AI)"]),("Not in MVP","Changes to seller ad auctions"),("Exit gate","Offline: Clear Pick has lower return rate than current #1 result")]),
   stage("Test","later","Prove it for shoppers, sellers and the P&L.",
     [("Tests",["A/B in 2 categories, 6 weeks (US) + 1 in India","Seller council feedback","Legal review (FTC, EU DMA ranking rules)"]),("Success","Return rate −5%, search-to-purchase time down, trust score +10 pts"),("Exit gate","Net revenue impact within agreed band")]),
   stage("Launch","later","Staged rollout with a holdout.",[("Plan",["Prime members, electronics + home","All categories US","India with seller-fairness messaging"]),("Exit gate","8-week holdout lift")]),
   stage("Deliver","later","Run it as a live product.",[("Operate",["Ranking audits","Review-fraud signals","Category coverage"]),("Grow","Extend to Alexa for Shopping answers")]),
   stage("Retire","later","Retire or fold in when the pattern becomes default search behaviour.",[("Trigger","Clear Pick logic merged into core ranking"),("Exit","Archive reasons model; keep audit trail")])]),
  B(type="plc",span=2,title="Amazon portfolio on the product life cycle",sub="Placement is analyst judgement from reported growth; hover a dot for the move",cls="C",items=[
   {"name":"US online stores","short":"Stores","stage":"Maturity","note":"Low-margin core, NA margin 7.7% (Q3 2026)","move":"Defend trust and speed","cls":"V"},
   {"name":"Advertising","short":"Ads","stage":"Growth","t":0.75,"note":"~$78B TTM, growth slowed to +11%","move":"Grow off-site, not on-search load","cls":"C"},
   {"name":"AWS","short":"AWS","stage":"Growth","t":0.6,"note":"+39%, 63% of op income","move":"Win AI workloads (Bedrock)","cls":"V"},
   {"name":"Prime subscriptions","short":"Prime","stage":"Maturity","note":"Subs $14.0B Q3 2026","move":"Keep value visible; fix cancellation","cls":"V"},
   {"name":"Amazon Now (India quick commerce)","short":"Now","stage":"Introduction","note":"360 dark stores vs Blinkit 2,243","move":"Density in top cities","cls":"V"},
   {"name":"Rufus shopping assistant","short":"Rufus","stage":"Decline","note":"Retired 13 May 2026 → Alexa for Shopping","move":"Retired","cls":"V"}])]},
{"id":"pm-upstream","group":"Product management","label":"Portfolio & Upstream Strategy","status":"ready",
 "intro":"Upstream product management: where to play, which bets to fund and how the concept fits the portfolio.",
 "blocks":[
  B(type="text",title="Strategic frame",cls="H",items=[{"head":"Where to play:","body":"search and discovery trust in the US store; seller fairness in India.","cls":"H"},{"head":"How to win:","body":"use first-party purchase and return data that no rival has, without adding ad load.","cls":"H"},{"head":"What not to do:","body":"another general shopping chatbot.","cls":"C"}]),
  tbl("Portfolio role",[("label","Business"),("role","Role"),("kpi","KPI to watch")],[{"label":"Stores","role":"Traffic and habit","kpi":"Conversion, return rate"},{"label":"Ads","role":"Retail profit","kpi":"Ad revenue per search vs trust score"},{"label":"AWS","role":"Group profit and AI capacity","kpi":"Backlog, margin"},{"label":"Prime","role":"Retention","kpi":"Renewal rate"}],span=None,cls="C"),
  B(type="cards",span=2,title="New product concepts to grow profit",sub="Each states the profit lever, evidence and risk",cls="H",cards=[
   card("Clear Pick","Lead concept · trust","One explained, ad-independent pick per search; sponsored results grouped.",["Lever: conversion, fewer returns","Evidence: ~54% sponsored top-25","Risk: ad yield"]),
   card("Seller Fair Rank (India)","India · sellers","Shows sellers why they rank where they do and what non-ad actions help.",["Lever: seller retention vs Flipkart","Risk: gaming"]),
   card("Verified-buyer review digest","Reviews","Highlights only verified-purchase, return-aware reviews.",["Lever: trust","Note: deterministic first, AI optional"]),
   card("Prime one-tap cancel","Non-AI fix","Clear cancellation after the FTC $2.5B settlement.",["Lever: trust, regulatory risk"],cls="C")]),
  B(type="cards",span=2,title="Does it need AI?",sub="Decision gate for each concept",cls="H",cards=[
   card("Sponsored grouping","No AI","Pure UI and policy change.",["Ship first"],status="done"),
   card("Clear Pick reasons","Some AI","Ranking from structured data; an LLM only phrases the reason.",["LLM out of the hot path"]),
   card("Seller Fair Rank","Mostly rules","Explainable rules on listing quality and price.",["AI for listing tips only"])])]},
{"id":"pm-downstream","group":"Product management","label":"Downstream: GTM, Sales & Ops","status":"ready",
 "intro":"Downstream product management: launch, positioning, pricing, sales enablement and operations for Clear Pick.",
 "blocks":[
  B(type="cards",span=2,title="Go-to-market",cls="H",cards=[
   card("Positioning","Message","'The best pick for you, not the highest bidder.'",["Proof: return-rate badge","Channel: search results page"]),
   card("Pricing","Free","Free for all shoppers; no change to Prime price.",["Monetisation via conversion and lower returns"]),
   card("Launch","Staged","Prime members → all US → India.",["Holdout throughout"])]),
  B(type="cards",span=2,title="Sales and seller enablement",cls="H",cards=[
   card("Seller Central","Enablement","Explain how Clear Pick is chosen; no pay-to-win.",["FAQ, webinars, India seller councils"]),
   card("Ads sales","Guardrail","Brief ad account teams on sponsored grouping and expected yield shifts.",["New ad formats beside, not above, the pick"])]),
  tbl("Operations runbook",[("label","Area"),("own","Owner"),("m","Metric")],[{"label":"Ranking audits","own":"Search science","m":"Monthly fairness report"},{"label":"Review fraud","own":"Trust & safety","m":"Fake-review takedowns"},{"label":"Support","own":"CS","m":"Contacts about 'why this pick'"},{"label":"Regulatory","own":"Legal/policy","m":"FTC/DMA findings: zero"}])]},
{"id":"pm-systems","group":"Product management","label":"Internal & External Products","status":"ready",
 "intro":"The internal systems (HRIS, CRM, ERP) and external platforms the concept depends on. Names are public or generic; Amazon's internal stack is not disclosed, so mappings are hypotheses.",
 "blocks":[
  B(type="cards",span=2,title="Internal products",cls="H",cards=[
   card("HRIS","People","Squad staffing, hiring for applied science and policy roles.",["~1.64M employees; ~30k corporate layoffs (2025-26)"],cls="V"),
   card("CRM","Customers and sellers","Seller Central cases, customer service contacts and Prime status.",["Feeds 'why this pick' support"]),
   card("ERP","Finance and supply","Returns cost, inventory and ad-revenue reconciliation.",["Measures return-rate savings"])]),
  B(type="cards",span=2,title="External products and platforms",cls="H",cards=[
   card("Seller Central","Sellers","Where Seller Fair Rank would live.",[]),
   card("Amazon Ads console","Advertisers","Sponsored grouping changes surface here.",[]),
   card("Alexa for Shopping","Shoppers","400M+ users; future channel for Clear Pick reasons.",[],cls="V"),
   card("AWS Bedrock","Infra","Hosts the reason-phrasing model.",[],cls="V")])]},
{"id":"pm-voc","group":"Product management","label":"Voice of Customer & Research","status":"ready",
 "intro":"What shoppers and sellers say today (desk evidence), and the research plan that will confirm or kill the concept.",
 "blocks":[
  B(type="text",title="What we hear",cls="V",items=[{"head":"Shoppers:","body":"88% doubt online reviews; 15% trust AI review summaries.","cls":"V"},{"head":"Search:","body":"~54% of top-25 results sponsored (Checkbook 2024).","cls":"V"},{"head":"India sellers:","body":"ad spend feels mandatory to rank (hypothesis from seller forums).","cls":"H"}]),
  tbl("Research plan (not yet run)",[("label","Method"),("n","Sample"),("q","Key question")],[{"label":"Survey","n":"400 (US + India)","q":"How often do you doubt the first result?"},{"label":"Interviews","n":"12","q":"Walk me through your last regretted purchase"},{"label":"Ad-load audit","n":"100 queries","q":"Share of sponsored slots above the fold"},{"label":"Seller interviews (India)","n":"6","q":"What decides your ad spend?"}]),
  B(type="cards",span=2,title="Hypotheses to validate",cls="H",cards=[
   card("H1","Problem","Shoppers can't tell best from paid.",["Kill if <30% report it"]),
   card("H2","Value","An explained pick reduces returns.",["Kill if no return-rate difference"]),
   card("H3","Business","Trust gains offset ad-yield loss.",["Kill if net revenue falls beyond band"])])]},
{"id":"pm-brief","group":"Product management","label":"Roadmap Brief & Risk","status":"ready",
 "intro":"One-page roadmap brief and risk register for Clear Pick. Everything here is a plan, not a result.",
 "blocks":[
  B(type="cards",span=2,title="Roadmap brief",cls="H",cards=[
   card("Now (0-3 months)","Discover","Run survey, interviews and ad-load audit.",["Ship sponsored grouping test"],status="now"),
   card("Next (3-9 months)","Build","Clear Pick MVP in 2 categories.",["Seller Fair Rank pilot in India"],status="next"),
   card("Later (9-18 months)","Scale","All categories; Alexa for Shopping integration.",[],status="later")]),
  tbl("Risk register",[("label","Risk"),("l","Likelihood"),("i","Impact"),("m","Mitigation")],[
   {"label":"Ad revenue falls","l":"High","i":"High","m":"Cap test scope; model yield; new ad formats beside the pick"},
   {"label":"Sellers game the pick","l":"Medium","i":"Medium","m":"Return-rate and verified-review signals; audits"},
   {"label":"Regulatory scrutiny of ranking","l":"Medium","i":"High","m":"Publish ranking principles; DMA review"},
   {"label":"AI reasons wrong or misleading","l":"Low","i":"High","m":"Reasons from structured data only; human-reviewed templates"}]),
  B(type="cards",span=2,title="Trade-offs documented",cls="H",cards=[
   card("Trust vs ad yield","Core trade-off","Short-term ad revenue may dip for long-term conversion.",[]),
   card("Global vs India","Focus","US first for data; India for seller fairness.",[])])]},
{"id":"pm-personas","group":"Product management","label":"Customer Personas","status":"ready",
 "intro":"Proto-personas from desk research. Names are illustrative; they will be rebuilt from survey and interview data.",
 "blocks":[B(type="personas",span=2,title="Amazon personas",cls="H",personas=[
  {"name":"Rachel Moore","segment":"US Prime family shopper","age":"38","location":"Columbus, Ohio","occupation":"Nurse","income":"$85k household","quote":"I just want the good one, not the one that paid to be first.","personality":["Busy","Practical"],"goals":["Fast, right purchase","Fewer returns"],"dreams":"Weekends without errands","skill":4,"skillLabel":"Frequent user","frustrations":["Sponsored clutter","Fake-looking reviews"],"channels":["Amazon app","Alexa"],"features":["Clear Pick","Return-rate badge"],"satisfaction":["Bought once, kept it"],"build":["Clear Pick + sponsored grouping"],"cls":"H","basis":"Desk research proto-persona"},
  {"name":"Arjun Mehta","segment":"India value seeker","age":"26","location":"Pune","occupation":"Software engineer","income":"₹12 LPA","quote":"I check Flipkart and quick-commerce apps before I buy anything here.","personality":["Deal-savvy","Sceptical"],"goals":["Best price","Genuine product"],"dreams":"Upgrade his phone every 2 years","skill":4,"skillLabel":"Power user","frustrations":["Price differences","Look-alike listings"],"channels":["Amazon app","YouTube reviews"],"features":["Price-trust signals","Clear Pick"],"satisfaction":["Fair price, genuine item"],"build":["Clear Pick India + price history"],"cls":"H","basis":"Desk research proto-persona"},
  {"name":"Sunita Rao","segment":"Small India seller","age":"44","location":"Jaipur","occupation":"Handicraft seller","income":"₹40 lakh annual sales","quote":"If I don't pay for ads, nobody sees my products.","personality":["Resilient","Cost-conscious"],"goals":["Visibility without ad tax","Predictable fees"],"dreams":"Export to the US","skill":2,"skillLabel":"Learning","frustrations":["Ad costs","Opaque ranking"],"channels":["Seller Central","WhatsApp seller groups"],"features":["Seller Fair Rank"],"satisfaction":["Orders without ad spend"],"build":["Seller Fair Rank pilot"],"cls":"H","basis":"Desk research proto-persona"}])]}]
open("AmazonPM.tsx","w").write("// Product-management lifecycle tabs for Amazon (generated). V verified, C calculated, S simulated, H hypothesis.\n// Independent case study by Priya Garg. Not affiliated with Amazon. Concepts and proto-personas are hypotheses from desk research until Phase 5 and primary research are run.\nexport const AMAZON_PM: any[] = "+json.dumps(PM,ensure_ascii=False,indent=1)+"\n")
print("ok")
