import json, os
U="10 Dec 2026"; WB="Myntra workbook Phases 1-4 (Notion, Dec 2026): RoC filing via Inc42, Business Standard, Fynd, CXOToday, Unicommerce, LocalCircles"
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
PM=[
{"id":"pm-lifecycle","group":"Product management","label":"Product Lifecycle","status":"ready",
 "intro":"End-to-end lifecycle for the working concept, Myntra Sure Fit (a hypothesis until Phase 5 scoring): conceive, plan, develop, test, launch, deliver, retire. Then where each part of Myntra's portfolio sits on the product life cycle.",
 "blocks":[
  B(type="stages",span=2,title="Lifecycle plan: Myntra Sure Fit",sub="Click a stage for activities, owners, exit gate and metrics",cls="H",stages=[
   stage("Conceive","now","Turn the core problem into a concept. Problem: “I can't be sure what arrives will fit and look like the photo, and if it doesn't, getting my money back is a hassle.” Concept: Sure Fit: a size pick based on what you kept and returned before, explained in one line (“You kept M in these 3 similar brands”). The non-AI foundation ships first: a Refund Clock (promised refund time, pickup guarantee, clear seal-tag rules).",
     [("Inputs",["Phases 1-4 desk research (done)","Size recs already cover ~85% of apparel (CXOToday, Jul 2026)","Only 33% of shoppers had all returns processed (LocalCircles, n=56k)"]),("Concept","Personal fit from your own history + predictable refunds"),("Exit gate","Survey: ≥40% report a fit-related return in last 5 orders and trust in current size recs ≤3.5/5")]),
   stage("Plan","next","Size the prize and write the PRD.",
     [("Sizing","Returns 17-25% of fashion orders; reverse logistics 5-7% of order value (industry benchmarks)"),("Portfolio fit","Protects repeat (repeat customers +25%) and margin; neutral to ad inventory"),("Artefacts",["PRD","Return-cost model","Consent and data-use spec (DPDP Act)"]),("Exit gate","Modelled return savings cover team cost within 12 months")]),
   stage("Develop","next","Build the smallest version that proves fewer wrong-size orders: 1 PM, 1 designer, 5 engineers, 1 applied scientist.",
     [("MVP scope",["Sure Fit card on top 20 apparel categories","Reason from your own keep/return history, no free-text AI","Refund Clock on order page (non-AI)"]),("Not in MVP","Body scans, virtual try-on"),("Exit gate","Offline: Sure Fit pick matches the kept size more often than current rec")]),
   stage("Test","later","Prove it for shoppers, brands and the P&L.",
     [("Tests",["A/B on repeat shoppers, 6 weeks","Brand feedback on size data sharing","Privacy review"]),("Success","Size-related returns −10%, conversion flat or up, refund complaints down"),("Exit gate","Net margin positive vs holdout")]),
   stage("Launch","later","Staged rollout with a holdout.",[("Plan",["Repeat shoppers in metros","All repeat shoppers","First-time shoppers using brand fit data"]),("Exit gate","8-week holdout lift")]),
   stage("Deliver","later","Run it as a live product.",[("Operate",["Fit-data quality by brand","Refund SLA tracking","Bias checks across body types"]),("Grow","Share anonymised fit feedback with brands to fix size charts")]),
   stage("Retire","later","Fold in when personal fit becomes the default size rec.",[("Trigger","Sure Fit logic merged into Size & Fit Intelligence"),("Exit","Keep consent records and audit trail")])]),
  B(type="plc",span=2,title="Myntra portfolio on the product life cycle",sub="Placement is analyst judgement from reported growth; hover a dot for the move",cls="C",items=[
   {"name":"Branded fashion marketplace","short":"Fashion","stage":"Maturity","note":"Marketplace revenue +3% (FY26)","move":"Defend with trust, not discounts","cls":"V"},
   {"name":"Advertising (retail media)","short":"Ads","stage":"Growth","note":"₹1,236 Cr, +35%","move":"Grow without hurting relevance","cls":"V"},
   {"name":"Beauty & personal care","short":"Beauty","stage":"Growth","t":0.3,"note":"Growing ~2x online beauty market","move":"Cross-sell to fashion base","cls":"V"},
   {"name":"M-Now (30-min fashion)","short":"M-Now","stage":"Introduction","note":"12+ cities, ~10% of orders where live","move":"Occasion and urgency use cases","cls":"V"},
   {"name":"Creator commerce","short":"Creators","stage":"Growth","t":0.15,"note":"10%+ of revenue","move":"Tie creators to fit content","cls":"V"},
   {"name":"Logistics as revenue","short":"Logistics","stage":"Decline","note":"Revenue −53% (FY26)","move":"Cost centre, not revenue line","cls":"H"}])]},
{"id":"pm-upstream","group":"Product management","label":"Portfolio & Upstream Strategy","status":"ready",
 "intro":"Upstream product management: where to play, which bets to fund and how the concept fits the portfolio.",
 "blocks":[
  B(type="text",title="Strategic frame",cls="H",items=[{"head":"Where to play:","body":"repeat shoppers in branded apparel and footwear, metro and aspirational Tier 2.","cls":"H"},{"head":"How to win:","body":"use each shopper's own keep/return history, which no rival has for them, to get size right first time.","cls":"H"},{"head":"What not to do:","body":"another general shopping chatbot (Maya exists) or a deeper discount.","cls":"C"}]),
  tbl("Portfolio role",[("label","Business"),("role","Role"),("kpi","KPI to watch")],[{"label":"Fashion marketplace","role":"Traffic and GMV","kpi":"Conversion, return rate"},{"label":"Ads","role":"Profit engine","kpi":"Ad revenue per session vs conversion"},{"label":"Beauty","role":"Growth and frequency","kpi":"Cross-category buyers"},{"label":"M-Now","role":"Urgency and metro loyalty","kpi":"Orders per dark store"}],span=None,cls="C"),
  B(type="cards",span=2,title="New product concepts to grow profit",sub="Each states the profit lever, evidence and risk",cls="H",cards=[
   card("Sure Fit","Lead concept · fit","Size pick from your own keep/return history, explained in one line.",["Lever: fewer returns, more repeat","Evidence: fashion returns 17-25%","Risk: thin history for new users"]),
   card("Refund Clock","Non-AI fix","Promised refund time, pickup guarantee and clear seal-tag rules on every order.",["Lever: trust and repeat","Evidence: only 33% had all returns processed"],cls="C"),
   card("Honest Listing flags","Listings","Flags products whose returns often say 'looks different'.",["Lever: fewer returns","Note: rules first, text mining optional"]),
   card("Occasion Rush","M-Now","Wedding/festival outfits with fit certainty and 30-min delivery.",["Lever: AOV","Risk: dark-store stock depth"])]),
  B(type="cards",span=2,title="Does it need AI?",sub="Decision gate for each concept",cls="H",cards=[
   card("Refund Clock","No AI","Ops, policy and tracking.",["Ship first"],status="done"),
   card("Sure Fit","Some AI","Ranking from structured keep/return data; template reasons, no free text.",["Model only where data is personal"]),
   card("Honest Listing flags","Mostly rules","Return-reason codes per listing; NLP only for free-text reasons.",["Human review before flagging"])])]},
{"id":"pm-downstream","group":"Product management","label":"Downstream: GTM, Sales & Ops","status":"ready",
 "intro":"Downstream product management: launch, positioning, pricing, brand enablement and operations for Sure Fit.",
 "blocks":[
  B(type="cards",span=2,title="Go-to-market",cls="H",cards=[
   card("Positioning","Message","'Your size, from what you kept.'",["Proof: 'fit kept' badge","Channel: product page size picker"]),
   card("Pricing","Free","Free for all shoppers; no Insider paywall.",["Monetisation via fewer returns and more repeat"]),
   card("Launch","Staged","Repeat metro shoppers → all repeat shoppers → new shoppers.",["Holdout throughout"])]),
  B(type="cards",span=2,title="Brand and seller enablement",cls="H",cards=[
   card("Brand portal","Enablement","Show brands anonymised fit feedback by size to fix their size charts.",["Opt-in data sharing"]),
   card("Ads sales","Guardrail","Sure Fit sits in the size picker, not in ad slots.",["No pay-to-be-recommended"])]),
  tbl("Operations runbook",[("label","Area"),("own","Owner"),("m","Metric")],[{"label":"Refund SLA","own":"Returns ops","m":"% refunds within promised time"},{"label":"Fit data quality","own":"Catalogue","m":"Brands with complete size data"},{"label":"Support","own":"CX","m":"Contacts about size or refunds"},{"label":"Privacy","own":"Legal","m":"Consent rate; DPDP findings: zero"}])]},
{"id":"pm-systems","group":"Product management","label":"Internal & External Products","status":"ready",
 "intro":"The internal systems (HRIS, CRM, ERP) and external platforms the concept depends on. Myntra's internal stack is not disclosed, so mappings are hypotheses.",
 "blocks":[
  B(type="cards",span=2,title="Internal products",cls="H",cards=[
   card("HRIS","People","Squad staffing for applied science and returns ops.",["Employee costs ₹776.9 Cr FY26"],cls="V"),
   card("CRM","Shoppers","Order and return history, Insider status, support cases (Meera bot).",["Source of keep/return signals"]),
   card("ERP","Finance and supply","Return cost, refunds and seller settlements.",["Measures return savings"])]),
  B(type="cards",span=2,title="External products and platforms",cls="H",cards=[
   card("Myntra Partner Portal","Brands and sellers","Where fit feedback would be shared.",[]),
   card("Ekart / M-Now network","Logistics","Pickup guarantee depends on reverse logistics.",[]),
   card("Size & Fit Intelligence","Existing AI","~85% coverage; Sure Fit extends it.",[],cls="V"),
   card("Maya assistant","Existing AI","Could surface Sure Fit reasons in chat.",[],cls="V")])]},
{"id":"pm-voc","group":"Product management","label":"Voice of Customer & Research","status":"ready",
 "intro":"What shoppers say today (desk evidence), and the research plan that will confirm or kill the concept.",
 "blocks":[
  B(type="text",title="What we hear",cls="V",items=[{"head":"App reviews:","body":"wrong sizes, substitutes without tags, bot-only support, seal-tag return rejections, slow refunds.","cls":"V"},{"head":"Market survey:","body":"only 33% of shoppers had all returns processed; apparel is 31% of return problems (LocalCircles, n=56k).","cls":"V"},{"head":"Ratings:","body":"Google Play 4.54, down from 4.62 over the year.","cls":"V"}]),
  tbl("Research plan (not yet run)",[("label","Method"),("n","Sample"),("q","Key question")],[{"label":"Survey","n":"~300 Myntra shoppers","q":"How many of your last 5 orders did you return, and why?"},{"label":"Interviews","n":"10","q":"Walk me through your last return on your phone"},{"label":"Review mining","n":"1,000 reviews","q":"Share of complaints about size vs refunds"},{"label":"Brand interviews","n":"4","q":"Would you use shopper fit feedback?"}]),
  B(type="cards",span=2,title="Hypotheses to validate",cls="H",cards=[
   card("H1","Problem","Fit doubt drives returns.",["Kill if <40% report a fit return"]),
   card("H2","Value","History-based picks beat the current size rec.",["Kill if no kept-size difference"]),
   card("H3","Trust","Refund certainty lifts repeat more than speed.",["Kill if shoppers rank speed first"])])]},
{"id":"pm-brief","group":"Product management","label":"Roadmap Brief & Risk","status":"ready",
 "intro":"One-page roadmap brief and risk register for Sure Fit. Everything here is a plan, not a result.",
 "blocks":[
  B(type="cards",span=2,title="Roadmap brief",cls="H",cards=[
   card("Now (0-3 months)","Discover","Run survey, interviews and review mining.",["Pilot Refund Clock in one city"],status="now"),
   card("Next (3-9 months)","Build","Sure Fit MVP in top 20 apparel categories.",["Honest Listing flags pilot"],status="next"),
   card("Later (9-18 months)","Scale","All categories; brand fit-feedback portal.",[],status="later")]),
  tbl("Risk register",[("label","Risk"),("l","Likelihood"),("i","Impact"),("m","Mitigation")],[
   {"label":"Thin history for new shoppers","l":"High","i":"Medium","m":"Fall back to current size rec; brand fit data"},
   {"label":"Privacy concerns about body/fit data","l":"Medium","i":"High","m":"Opt-in consent, DPDP review, no body photos"},
   {"label":"Brands' size charts inconsistent","l":"High","i":"Medium","m":"Fit feedback portal; per-brand calibration"},
   {"label":"Refund promise breaks in peak sales","l":"Medium","i":"High","m":"Start in one city; SLA buffers during EORS"}]),
  B(type="cards",span=2,title="Trade-offs documented",cls="H",cards=[
   card("Fewer returns vs looser returns","Core trade-off","Easy returns win orders; predictable returns win repeat.",[]),
   card("Personal data vs privacy","Data","Better fit needs history; keep it opt-in and explainable.",[])])]},
{"id":"pm-personas","group":"Product management","label":"Customer Personas","status":"ready",
 "intro":"Proto-personas from desk research. Names are illustrative; they will be rebuilt from survey and interview data.",
 "blocks":[B(type="personas",span=2,title="Myntra personas",cls="H",personas=[
  {"name":"Ananya Kulkarni","segment":"Gen Z trend-seeker","age":"20","location":"Pune","occupation":"College student","income":"₹8k/month allowance","quote":"Every brand's M is different. I order two sizes and return one.","personality":["Trend-driven","Social"],"goals":["Look current for less","Fewer return trips"],"dreams":"Build a creator following","skill":5,"skillLabel":"Power user","frustrations":["Brand-to-brand size gaps","Refund delays"],"channels":["Myntra app","Instagram","GlamStream"],"features":["Sure Fit","Refund Clock"],"satisfaction":["Kept the first size"],"build":["Sure Fit + Refund Clock"],"cls":"H","basis":"Desk research proto-persona"},
  {"name":"Rohit Verma","segment":"Tier 2 upgrader","age":"27","location":"Indore","occupation":"Bank officer","income":"₹6 LPA","quote":"I moved from cheap sites to real brands. I can't afford a refund stuck for two weeks.","personality":["Careful","Aspirational"],"goals":["Buy a real brand without regret","Clear refund timing"],"dreams":"Dress like his city's best-dressed","skill":3,"skillLabel":"Regular user","frustrations":["Failed pickups","Seal-tag rejections"],"channels":["Myntra app","YouTube"],"features":["Refund Clock","Sure Fit"],"satisfaction":["Refund on promised day"],"build":["Refund Clock first"],"cls":"H","basis":"Desk research proto-persona"},
  {"name":"Kavya Srinivasan","segment":"Occasion buyer","age":"29","location":"Lucknow","occupation":"Teacher","income":"₹7 LPA","quote":"For a wedding, I can't risk the wrong size arriving two days before.","personality":["Planner","Detail-focused"],"goals":["Right outfit by the date","No last-minute returns"],"dreams":"Stand out at family weddings","skill":3,"skillLabel":"Regular user","frustrations":["Ethnic sizing varies","Photo vs real colour"],"channels":["Myntra app","WhatsApp family groups"],"features":["Sure Fit","Honest Listing flags","M-Now"],"satisfaction":["Fits first time, arrives in time"],"build":["Occasion Rush with Sure Fit"],"cls":"H","basis":"Desk research proto-persona"}])]}]
out=os.path.join(os.path.dirname(__file__),"..","MyntraPM.tsx.txt")
open(out,"w").write("// Product-management lifecycle tabs for Myntra (generated). V verified, C calculated, S simulated, H hypothesis.\n// Independent case study by Priya Garg. Not affiliated with Myntra or Flipkart. Concepts and proto-personas are hypotheses from desk research until Phase 5 and primary research are run.\nexport const MYNTRA_PM: any[] = "+json.dumps(PM,ensure_ascii=False,indent=1)+"\n")
print("ok")
