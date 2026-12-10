import json
U="10 Dec 2026"; WB="Temple workbook Phases 1-4 (Notion, Dec 2026)"; AU="Temple Brand Autopsy (Notion, Dec 2026)"
def b(**k):
    k.setdefault("updated",U); return k
theme={
 "fontImport":"https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Fraunces:opsz,wght@9..144,400;9..144,600&display=swap",
 "headFont":"'Inter', system-ui, sans-serif","bodyFont":"'Inter', system-ui, sans-serif",
 "colors":{"cream":"#F6F3EE","paper":"#FFFFFF","sand":"#ECE6DC","forest":"#111111","deep":"#0A0A0A","terra":"#B8925A","terraL":"#D9BF94","sage":"#5E5A55","rule":"#DDD6CB","calc":"#2F5D73","faint":"#F4ECDF","heatRgb":"184,146,90","side":"#0A0A0A"},
 "palette":["#B8925A","#111111","#2F5D73","#6B4E8F","#2E6B57","#D9BF94","#8C8780","#0A0A0A"],
 "wordmark":{"text":"TEMPLE","font":"'Inter', system-ui, sans-serif","weight":600,"italic":False,"upper":True,"tracking":"0.32em","sideColor":"#B8925A","bg":"#0A0A0A","color":"#F6F3EE","size":34},
 "tagline":"A wearable for blood flow to the brain",
 "sideAccent":"#B8925A",
 "swatches":[{"name":"Black Mirror","hex":"#0A0A0A"},{"name":"True Gold","hex":"#B8925A"},{"name":"Real Jade","hex":"#2E6B57"},{"name":"Deep Blue","hex":"#2F5D73"},{"name":"Purple Funk","hex":"#6B4E8F"},{"name":"Bone","hex":"#F6F3EE"}],
 "type":[{"role":"Headlines","css":"'Inter', system-ui, sans-serif","weight":600,"size":30,"sample":"Know your state, live.","note":"Temple's own typeface is not disclosed; Inter is the analyst's stand-in."},
         {"role":"Body","css":"'Inter', system-ui, sans-serif","weight":400,"size":16,"sample":"Entropy 142 · refreshed every second","note":"Same family for UI text."}],
 "identity":["Product: Temple 01, a <2 g sensor worn at the temple.","Finishes named after the six launch colours (True Gold, Rose Gold, Black Mirror, Real Jade, Deep Blue, Purple Funk).","Voice: founder-led, bold, contrarian.","Hex values are analyst approximations of the colour names, not official specifications."]}
K=lambda label,value,cls,source,note=None,tone=None: {k:v for k,v in dict(label=label,value=value,cls=cls,source=source,note=note,tone=tone).items() if v is not None}
planned=lambda id,label,txt:{"id":id,"label":label,"status":"planned","intro":txt,"blocks":[{"type":"planned","title":"Planned for Phases 5-12","text":txt+" This tab fills in after Priya reviews Phases 1-4."}]}
tabs=[
{"id":"overview","label":"Executive Overview","status":"ready","intro":"Deepinder Goyal's post-Zomato hardware bet: a forehead wearable that claims to read blood flow to the brain. Pre-revenue, pre-shipping, heavily funded.","blocks":[
 b(type="brandkit",span=2,title="Brand kit",sub="Colours from the six launch finishes; type is a stand-in",cls="C",source="Temple launch coverage (Nov 2026)"),
 {"type":"kpis","items":[
  K("Seed round","$54M","V","TechCrunch (27 Feb 2026)","at ~$190M post-money"),
  K("Reported valuation","$375M","V","Moneycontrol via Inc42 (27 Jul 2026)","ESOP buyback; 1.97x in 5 months","good"),
  K("Launch price","₹85,000","V","Reuters (11 Nov 2026)","~$907, no subscription"),
  K("Countries with orders","62+","V","Reuters, company-reported (11 Nov 2026)","in first 10 days","good"),
  K("Team","~200-220","V","Inc42 (27 Jul 2026)","30+ invested at seed"),
  K("Validation study","n = 23","V","ThePrint (8 Sep 2026)","preprint, not peer-reviewed","bad"),
  K("Expected India share of units","≤1%","V","Founder statement via Business Today (8 Nov 2026)"),
  K("Price vs India smartwatch ASP","34x","C","IDC (2 Mar 2026) and Reuters","₹85k vs $26.5 ASP")]},
 b(type="text",title="Key findings (Phases 1-4)",cls="V",source=WB,items=[
  {"head":"Hype ahead of proof:","body":"valuation doubled to $375M in five months with no disclosed revenue or shipments.","cls":"C"},
  {"head":"Evidence gap:","body":"the only public validation is a 23-person, non-peer-reviewed preprint in healthy 18-30-year-olds; named doctors call the claims a 'gimmick'.","cls":"V"},
  {"head":"Wrong home market by design:","body":"India's wearable market is cheap and shrinking (114.2M units, −4%; smartwatch ASP $26.5), so Temple sells globally.","cls":"V"},
  {"head":"Pricing as the wedge:","body":"over three years Temple ($907) costs less than Whoop Life ($1,077) but more than Oura ($565).","cls":"C"}],
  quote="I can see my heart rate and sleep, but not my state right now, and I can't tell whether a new number like Entropy is real or what to do about it."),
 b(type="text",title="Executive read (pre-Phase 5)",cls="H",source=WB,paras=[
  "The opportunity space is trust and actionability: turning a new, contested metric into something buyers believe and act on.",
  "Temple's constraint is credibility, not demand. Independent validation is the gating item for every later phase.",
  "Primary research (buyer survey, athlete interviews) has not been run, so customer findings are hypotheses."])]},
{"id":"market","label":"Market Intelligence","status":"ready","intro":"India's wearable market is shrinking and cheap; the money is in global premium subscription wearables.","blocks":[
 {"type":"kpis","items":[
  K("India wearables 2025","114.2M","V","IDC (2 Mar 2026)","−4.0% YoY","bad"),
  K("India smartwatches 2025","28.9M","V","IDC (2 Mar 2026)","−17.6% YoY","bad"),
  K("India smart ring ASP","$159.7","V","IDC (2 Mar 2026)","rings −30.6% units"),
  K("Whoop + Oura revenue","~$2.1B+","C","Whoop run-rate, Oura 2025 guidance","TAM anchor")]},
 b(type="bars",title="India wearable category growth, 2025",cls="V",rows=[{"label":"Smart glasses","value":1541},{"label":"All wearables","value":-4.0},{"label":"Smartwatches","value":-17.6},{"label":"Smart rings","value":-30.6}],unit="%",source="IDC India wearables (2 Mar 2026)"),
 b(type="bars",title="Price vs India average selling price",cls="C",rows=[{"label":"Temple 01","value":907},{"label":"Smart ring ASP","value":159.7},{"label":"Smartwatch ASP","value":26.5}],unit=" $",source="IDC (2 Mar 2026); Reuters (11 Nov 2026)"),
 b(type="table",title="Market sizing",cls="C",span=2,search=False,cols=[{"key":"label","label":"Layer"},{"key":"size","label":"Size"},{"key":"cls","label":"Tag"},{"key":"s","label":"Basis"}],rows=[
  {"label":"TAM anchor","size":"~$2.1B+ (Whoop + Oura revenue, 2025)","cls":"Calculated","s":"Company/press figures"},
  {"label":"SAM","size":"Low single-digit millions of buyers paying >$500","cls":"Hypothesis","s":"Analyst judgement"},
  {"label":"SOM 2027","size":"5k-50k units ($4.5M-$45.4M)","cls":"Simulated","s":"Illustrative scenarios"}],
  source=WB,limits="Temple discloses no units or revenue; SOM is illustrative only.")]},
{"id":"competitors","label":"Competitor Analysis","status":"ready","intro":"Premium wearables win with familiar metrics plus a subscription. Temple tries the opposite.","blocks":[
 b(type="bars",title="3-year cost of ownership",cls="C",rows=[{"label":"Whoop Life","value":1077},{"label":"Temple 01","value":907},{"label":"Whoop One","value":597},{"label":"Oura","value":565}],unit=" $",source="Whoop, Oura price pages (2026); Reuters (11 Nov 2026)"),
 b(type="bars",title="Valuation",cls="V",rows=[{"label":"Oura (Sep 2025)","value":10.9},{"label":"Whoop (Mar 2026)","value":10.1},{"label":"Temple (Jul 2026)","value":0.375}],unit=" $B",source="Fortune (23 Sep 2025); Yahoo Finance (31 Mar 2026); Inc42 (27 Jul 2026)"),
 b(type="table",title="Competitor landscape",cls="V",span=2,search=False,cols=[{"key":"label","label":"Brand"},{"key":"form","label":"Form"},{"key":"price","label":"Price"},{"key":"scale","label":"Scale"},{"key":"s","label":"Source"}],rows=[
  {"label":"Temple 01","form":"Forehead sensor, <2 g","price":"₹85,000 / ~$907, no subscription","scale":"Pre-orders, 62+ countries","s":"Reuters Nov 2026"},
  {"label":"Whoop","form":"Wrist strap","price":"$199-359/yr","scale":"2.5M+ members, $1.1B run-rate","s":"Yahoo Finance Mar 2026"},
  {"label":"Oura","form":"Ring","price":"$349 + $5.99/mo","scale":"5.5M rings, >$1B revenue","s":"Fortune Sep 2025"},
  {"label":"Ultrahuman","form":"Ring","price":"Hardware, no subscription","scale":"₹565 Cr FY25, 2.7% India","s":"Entrackr Sep 2025"}],source=WB),
 b(type="swot",title="Temple SWOT",cls="H",span=2,s=["Founder reach and launch speed","No-subscription pricing","$54M capital, $375M valuation"],w=["One 23-person preprint","Specs (battery, warranty) undisclosed","No recurring revenue"],o=["Validated head-site metrics as a new category","Team/coach dashboards","Research-device programme"],t=["Doctors' public criticism and regulator calls","Whoop/Oura adding a 'state' score","Medical-clearance timelines"],source="Phase 1 and 3 pages (Notion, Dec 2026)",method="Facts are public data; the grouping is analyst judgement.")]},
{"id":"customers","label":"Customer Analytics","status":"partial","intro":"Desk evidence only. Survey and interviews are designed but not run.","blocks":[
 {"type":"kpis","items":[
  K("Public doctor critics (Reuters)","3","V","Reuters (11 Nov 2026)","largest has 328K followers","bad"),
  K("Athletes seen wearing","Gill, Sindhu","V","Reuters (11 Nov 2026)"),
  K("Primary research run","None","V",WB,"hypotheses only","bad")]},
 b(type="heatmap",title="Buyer doubt curve (hypothesis)",cls="H",span=2,rowHead="Stage",cols=["Doubt (1-3)"],rowLabels=["See it on X / athlete","Read doctors' criticism","Pre-order at ₹85k","Wait up to 3 months","First week of wear","Week 4: does Entropy change what I do?"],values=[[1],[3],[2],[3],[2],[3]],method="Hypothesised scores from the Phase 4 journey map."),
 b(type="text",title="Segments (proto, hypothesis)",cls="H",source=WB,items=[
  {"head":"Elite athletes with a coach:","body":"want overload and recovery signals; most likely to keep wearing.","cls":"H"},
  {"head":"Quantified-self buyers:","body":"already own Whoop or Oura; buy for the new metric, churn if it doesn't drive decisions.","cls":"H"},
  {"head":"Status and gift buyers:","body":"buy the founder story; lowest expected retention.","cls":"H"}])]},
planned("strategy","Product Strategy","Opportunity scoring and the product pick (Phases 5-6)."),
planned("roadmap","Product Roadmap","PRD and roadmap (Phase 7)."),
planned("ai","AI Architecture","Whether and where AI is needed (Phase 8)."),
{"id":"financial","label":"Financial Model","status":"partial","intro":"Funding is public; units and revenue are not. Scenarios are simulated.","blocks":[
 b(type="xy",kind="column",title="Valuation path",cls="V",sub="USD millions",labels=["Seed (Feb 2026)","Buyback (Jul 2026)","Interest, unconfirmed"],series=[{"name":"Valuation","values":[190,375,500]}],prefix="$",unit="M",digits=0,source="TechCrunch (27 Feb 2026); Inc42 (27 Jul 2026)"),
 b(type="bars",title="SIM 2027 shipment scenarios (revenue)",cls="S",rows=[{"label":"Low · 5k units","value":4.5},{"label":"Base · 20k units","value":18.1},{"label":"High · 50k units","value":45.4}],unit=" $M",source="Simulated at $907/unit (7 Dec 2026)"),
 b(type="table",title="Unit economics (hypothesis)",cls="H",span=2,search=False,cols=[{"key":"label","label":"Line"},{"key":"v","label":"Value"},{"key":"t","label":"Tag"}],rows=[
  {"label":"Price","v":"~$907","t":"Verified"},{"label":"Recurring revenue","v":"$0 (lifetime software)","t":"Verified"},
  {"label":"Hardware COGS","v":"$80-150","t":"Hypothesis"},{"label":"Software, grips, onboarding over 3 yrs","v":"$100-250","t":"Hypothesis"},
  {"label":"Units/yr to justify $375M at 5x revenue","v":"~82,700","t":"Calculated"}],source=AU)]},
planned("analytics","Product Analytics","North Star, experiment design and metrics (Phase 11)."),
planned("recs","Recommendations","Executive recommendation (Phase 12)."),
{"id":"autopsy","label":"Brand Autopsy","status":"ready","intro":"Priya's opinionated verdict, from the full Brand Autopsy in Notion.","blocks":[
 b(type="text",title="Verdict and hot takes",cls="O",source=AU,span=2,items=[
  {"head":"Moat:","body":"2/5: validated science and data are the only durable moat available, and neither exists yet.","cls":"O"},
  {"head":"Hot take:","body":"Temple has sold the founder before it has proven the sensor. That works exactly once.","cls":"O"},
  {"head":"Hot take:","body":"'Lifetime software, no subscription' is a great launch promise and a terrible business model.","cls":"O"},
  {"head":"Hot take:","body":"Temple doubled its valuation without shipping a device. The next round will price the reviews, not the founder.","cls":"O"},
  {"head":"UAmore relevance:","body":"★★★☆☆: waitlist drops and founder voice transfer; claims discipline is the big lesson.","cls":"O"}],
  quote="5.9 / 10. A brilliant launch of an unproven product."),
 b(type="bars",title="Autopsy scorecard",cls="O",rows=[{"label":"Brand clarity","value":6},{"label":"Innovation","value":9},{"label":"Marketing","value":8},{"label":"Business model","value":4},{"label":"Moat","value":3},{"label":"Scalability","value":6},{"label":"Execution","value":5}],unit="/10",source=AU)]}]
TEMPLE={"name":"Temple","focus":"Consumer health wearables (Deepinder Goyal's post-Zomato venture)","accent":"#B8925A","theme":theme,"asOf":U,
 "entities":["Temple","Whoop","Oura","Ultrahuman","Apple Watch","Eternal"],
 "disclosure":"Independent case study by Priya Garg. Not affiliated with, endorsed by or based on confidential information from Temple Private Limited, Deepinder Goyal or Eternal Limited. Not medical advice or a finding on whether the device works. Figures marked Verified come from public sources named under each chart. No AI backend is connected to this dashboard.",
 "tabs":tabs}
S=f"Temple workbook Phases 1-4 (Notion, Dec 2026)"
PM=[
{"id":"pm-lifecycle","group":"Product management","label":"Product Lifecycle","status":"ready","intro":"Where each part of Goyal's health portfolio sits on the product life cycle. No product pick until Phase 5.","blocks":[
 b(type="plc",span=2,title="Temple portfolio on the product life cycle",sub="Placement is analyst judgement; hover a dot for the move",cls="H",items=[
  {"name":"Temple 01 (Batch 01)","short":"T01","stage":"Introduction","t":0.4,"note":"Pre-orders from 62+ countries; ships early 2027","move":"Deliver on time; publish validation","cls":"V"},
  {"name":"Entropy / BrainFlow software","short":"App","stage":"Introduction","t":0.2,"note":"Lifetime software, no subscription","move":"Turn the score into one action","cls":"H"},
  {"name":"Continue Research (longevity lab)","short":"Lab","stage":"Introduction","t":0.1,"note":"$25M commitment (Oct 2025)","move":"Feed peer-reviewed studies","cls":"V"},
  {"name":"Team / coach dashboard (concept)","short":"Team","stage":"Introduction","t":0.0,"note":"Not announced","move":"Recurring revenue without consumer subscription","cls":"H"}],source=S)]},
{"id":"pm-voc","group":"Product management","label":"Voice of Customer & Research","status":"partial","intro":"Public voices so far, and the research still to run.","blocks":[
 b(type="table",title="Public voices (desk research)",cls="V",span=2,search=False,cols=[{"key":"label","label":"Voice"},{"key":"says","label":"What they say"},{"key":"s","label":"Source"}],rows=[
  {"label":"Doctors (Philips, Bagai, Philip)","says":"'Biggest health scam', 'gimmick'; optical sensor reads the scalp artery, not the brain","s":"Reuters, 11 Nov 2026"},
  {"label":"Company","says":"Now 'a fitness tracker and wellness device' with 'emerging science'","s":"Reuters, 11 Nov 2026"},
  {"label":"Buyers","says":"Orders from 62+ countries in 10 days","s":"Reuters (company-reported)"}],source=S),
 b(type="cards",span=2,title="Research plan (not yet run)",cls="H",cards=[
  {"head":"Buyer survey","tag":"n≥300 premium wearable owners","body":"Is evidence a bigger barrier than price?","bullets":["Exit: top-3 barrier ranking"],"cls":"H"},
  {"head":"Athlete and coach interviews","tag":"12 interviews","body":"Which decisions would a live state score change?","bullets":["Exit: 3+ repeatable decisions"],"cls":"H"},
  {"head":"Early-wearer diary","tag":"After Batch 01 ships","body":"Week 1-4 wear and action logs.","bullets":["Exit: week-4 wear rate"],"cls":"H"}],source=S)]},
{"id":"pm-personas","group":"Product management","label":"Customer Personas","status":"partial","intro":"Proto-personas from desk research. Not validated.","blocks":[
 b(type="personas",span=2,title="Temple proto-personas",cls="H",personas=[
  {"name":"Kabir S.","segment":"Elite athlete with a coach","age":"24","location":"Bengaluru / training abroad","occupation":"Professional cricketer","income":"High","quote":"Tell me when I'm overloaded before my coach has to.","personality":["Driven","Data-curious"],"goals":["Avoid overtraining","Recover faster"],"dreams":"Play every match of the season","skill":3,"skillLabel":"Owns a Whoop","frustrations":["Too many numbers","No clear action"],"channels":["Coach","Instagram","X"],"features":["Overload alert","Coach view"],"satisfaction":["One clear prompt a day"],"build":["Action per state"],"cls":"H","basis":"Desk research proto-persona"},
  {"name":"Maya R.","segment":"Quantified-self early adopter","age":"34","location":"London","occupation":"Product lead","income":"£95k","quote":"I'll try any new metric once. I keep the ones I trust.","personality":["Sceptical","Early adopter"],"goals":["Understand stress and focus"],"dreams":"Never burn out again","skill":5,"skillLabel":"Owns Oura and Whoop","frustrations":["Unproven claims","Subscriptions"],"channels":["Reddit","Podcasts"],"features":["Published validation","Data export"],"satisfaction":["Evidence she can read"],"build":["Public 'can and can't measure' page"],"cls":"H","basis":"Desk research proto-persona"},
  {"name":"Rohan G.","segment":"Status / gift buyer","age":"41","location":"Dubai","occupation":"Founder","income":"Very high","quote":"If Deepinder built it, I want one.","personality":["Founder-fan","Impulsive"],"goals":["Be early"],"dreams":"Peak performance at work","skill":2,"skillLabel":"Light user","frustrations":["Adhesive comfort","Waiting months"],"channels":["X","WhatsApp groups"],"features":["Design finishes","Simple daily summary"],"satisfaction":["Looks good, easy to read"],"build":["Weekly summary"],"cls":"H","basis":"Desk research proto-persona"}],source=S)]}]
hdr="// Temple dashboard data (generated). V verified, C calculated, S simulated, H hypothesis, O opinion.\n// Source: Temple Product Intelligence Workbook in Notion (Phases 1-4, Data Register) and Temple Brand Autopsy (Dec 2026).\n"
open("TempleData.tsx","w").write(hdr+"export const TEMPLE: any = "+json.dumps(TEMPLE,ensure_ascii=False,indent=1)+"\n")
open("TemplePM.tsx","w").write("// Product-management tabs for Temple (generated, lean). Independent case study by Priya Garg. Not affiliated with Temple. Proto-personas and concepts are hypotheses until Phase 5 and primary research.\nexport const TEMPLE_PM: any[] = "+json.dumps(PM,ensure_ascii=False,indent=1)+"\n")
