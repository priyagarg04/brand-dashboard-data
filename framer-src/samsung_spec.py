import json
U="10 Dec 2026"
SRC="Samsung workbook Phases 1-4 (Notion, Dec 2026): Samsung Q3 2026 results, FY2025 report, Samsung India RoC filing, Counterpoint, Omdia, IDC, 91mobiles"
def kp(label,cls,value,source,note=None,tone=None):
    d={"label":label,"cls":cls,"value":value,"source":source}
    if note: d["note"]=note
    if tone: d["tone"]=tone
    return d
def bars(title,cls,rows,unit,source,**kw):
    d={"type":"bars","title":title,"cls":cls,"rows":[{"label":a,"value":b} for a,b in rows],"unit":unit,"source":source,"updated":U}; d.update(kw); return d
def table(title,cls,cols,rows,source,**kw):
    d={"type":"table","title":title,"cls":cls,"search":False,"cols":[{"key":k,"label":l} for k,l in cols],"rows":rows,"source":source,"updated":U}; d.update(kw); return d
def text(title,cls,items=None,paras=None,source=SRC,**kw):
    d={"type":"text","title":title,"cls":cls,"source":source,"updated":U}
    if items: d["items"]=[{"head":h,"body":b,"cls":c} for h,b,c in items]
    if paras: d["paras"]=paras
    d.update(kw); return d
def planned(t): return {"type":"planned","title":"Planned for Phases 5-12","text":t+" This tab fills in after Priya reviews Phases 1-4."}
Q3="Samsung Electronics Q3 2026 earnings release (Oct 2026)"
FY="Samsung Electronics FY2025 annual results (Jan 2026)"
SIE="Samsung India Electronics FY26 RoC filing via Tofler/Entrackr (Nov 2026)"
CPIN="Counterpoint India Smartphone Tracker Q3 2026 (Nov 2026)"
OMGL="Omdia global smartphone shipments Q3 2026 (Oct 2026)"
B91="91mobiles smartphone loyalty survey (2026)"
font="'Manrope', system-ui, sans-serif"
theme={"fontImport":"https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap",
 "headFont":font,"bodyFont":font,
 "colors":{"cream":"#F4F6FA","paper":"#FFFFFF","sand":"#E6EAF2","forest":"#1428A0","deep":"#000000","terra":"#1428A0","terraL":"#7F8FD9","sage":"#5B6170","rule":"#D9DEE8","calc":"#0077C8","faint":"#EEF1FB","heatRgb":"20,40,160","side":"#000000"},
 "palette":["#1428A0","#000000","#0077C8","#7F8FD9","#5B6170","#00A3E0","#B8C0D9","#2E3440"],
 "wordmark":{"text":"SAMSUNG","font":font,"weight":800,"italic":False,"upper":True,"tracking":"0.14em","sideColor":"#FFFFFF","bg":"#1428A0","color":"#FFFFFF","size":40},
 "tagline":"Do What You Can't","sideAccent":"#7F8FD9",
 "swatches":[{"name":"Samsung Blue","hex":"#1428A0"},{"name":"Black","hex":"#000000"},{"name":"White","hex":"#FFFFFF"},{"name":"Galaxy Sky","hex":"#0077C8"},{"name":"Soft Blue","hex":"#7F8FD9"},{"name":"Cool Grey","hex":"#5B6170"}],
 "type":[{"role":"Headlines","css":font,"weight":800,"size":30,"sample":"Do What You Can't","note":"Manrope is a free stand-in for SamsungSharpSans and SamsungOne, which are licensed."},
         {"role":"Body","css":font,"weight":400,"size":16,"sample":"Galaxy AI is here","note":"Same family for UI text."}],
 "identity":["Logo: wide uppercase SAMSUNG wordmark, historically on a blue ellipse.","Colour: Samsung Blue on black and white, lots of white space.","Voice: confident, engineering-led, 'Do What You Can't'.","Hex values are approximations from public touchpoints, not official specifications."]}
tabs=[]
tabs.append({"id":"overview","label":"Executive Overview","status":"ready",
 "intro":"Samsung is a memory company with a phone brand on top. In Q3 2026 chips (DS) made 99.2% of operating profit while phones and TVs lost money. In India Samsung is still #1 by share, but Apple is catching up on value. Phases 1-4 point to one customer problem: buyers are paying more and keeping phones longer, so they need to know the phone will stay good and get fixed fast.",
 "blocks":[{"type":"brandkit","span":2,"title":"Brand kit","sub":"Colours and type approximated from public brand touchpoints","cls":"C","source":"Samsung public website and app (Dec 2026)","updated":U},
  {"type":"kpis","items":[kp("Revenue Q3 2026","V","₩195.3T",Q3),kp("Operating profit Q3 2026","V","₩107.4T",Q3,"memory super-cycle","good"),
   kp("Chips (DS) share of OP","C","99.2%",Q3,"₩106.5T of ₩107.4T"),kp("Device eXperience (DX) OP","V","−₩0.8T",Q3,"phones + TVs + appliances","bad"),
   kp("India smartphone share Q3 2026","V","17% (#1)",CPIN,"vivo 16%"),kp("Samsung India FY26 revenue","V","₹1,11,183 Cr",SIE,"+1.2% YoY"),
   kp("Samsung India FY26 profit","V","₹7,228 Cr",SIE,"−36% YoY","bad"),kp("Apple India FY26 revenue","V","₹1.04 lakh Cr","Apple India RoC filing via Entrackr (Nov 2026)","+31% YoY")]},
  text("Key findings (Phases 1-4)","V",[("Profit engine:","memory (DS) made ₩106.5T of ₩107.4T operating profit in Q3 2026; devices lost ₩0.8T.","V"),
   ("India squeeze:","Samsung India grew 1.2% in FY26 while Apple India grew 31% and is now close in revenue.","V"),
   ("Loyalty gap:","50.3% of Samsung owners would buy Samsung again vs 70.2% for Apple (91mobiles).","V"),
   ("AI is not the hook:","Galaxy AI satisfaction is 42.7% vs 63.8% for Google Pixel owners (91mobiles).","V")],quote="I'm paying more and keeping my phone longer, so I need to know it will stay good and get fixed fast if it doesn't. (core problem, hypothesis)"),
  text("Executive recommendation (pre-Phase 5)","H",paras=["The opportunity space is ownership confidence: make a Galaxy feel like a safe 4-5 year purchase, with guaranteed updates, fast repair and fair resale.","Test the non-AI fix first (an ownership promise and repair turnaround), before adding more Galaxy AI features that owners already rate below rivals.","Do not lead with another AI assistant: awareness of Galaxy AI is ~80%, so the gap is satisfaction and trust, not reach."])]})
tabs.append({"id":"market","label":"Market Intelligence","status":"ready","intro":"Global smartphones are a shrinking, two-horse race at the top; India is the volume battleground, and memory is where the money is in 2026.",
 "blocks":[{"type":"kpis","items":[kp("Global smartphones 2025","V","1,260.3M units","IDC Worldwide Quarterly Mobile Phone Tracker (Jan 2026)"),kp("Samsung units 2025","V","241.2M","IDC (Jan 2026)","Apple 247.8M"),
   kp("Global market Q3 2026","V","−20% YoY",OMGL,"memory cost squeeze","bad"),kp("India market Q3 2026","V","35.8M units","Omdia India Q3 2026 (Nov 2026)","−26% YoY","bad"),
   kp("DRAM market","V","~$200B","Samsung Data Register, Phase 2 (Notion; memory trackers, Nov 2026)","2026 estimate as reported"),kp("Samsung DRAM share","V","38%","TrendForce (Q3 2026)","CXMT 9%")]},
  bars("Global smartphone share, Q3 2026","V",[("Samsung",23),("Apple",22),("Xiaomi",12),("OPPO",9),("vivo",8),("Others",26)],"%",OMGL),
  bars("India smartphone share, Q3 2026","V",[("Samsung",17),("vivo",16),("OPPO",12),("Xiaomi",12),("Others",43)],"%",CPIN,limits="Counterpoint value/volume methods differ from Omdia unit counts."),
  table("Market map","V",[("label","Market"),("size","Size / signal"),("pos","Samsung position"),("s","Source")],[
   {"label":"Global smartphones","size":"1,260.3M units (2025)","pos":"#2 in 2025 units, #1 in Q3 2026 share","s":"IDC; Omdia"},
   {"label":"India smartphones","size":"35.8M units Q3 2026 (−26%)","pos":"#1, 17%","s":"Counterpoint; Omdia"},
   {"label":"Memory (DRAM)","size":"~$200B run-rate","pos":"#1, 38%","s":"TrendForce"},
   {"label":"TVs","size":"Value share 2025","pos":"#1, 29.1% value; TCL ties on LCD units","s":"Omdia TV tracker"},
   {"label":"India sub-₹20k phones","size":"−47% YoY Q3 2026","pos":"Exposed via Galaxy A/M","s":"Counterpoint"}],"Samsung Data Register (Notion)",span=2)]})
tabs.append({"id":"competitors","label":"Competitor Analysis","status":"ready","intro":"Apple wins on loyalty and value, Chinese brands win on price per spec, and TCL is matching Samsung on TV units.",
 "blocks":[bars("India smartphone units, Q3 2026","V",[("Samsung",6.7),("vivo",6.4),("OPPO",4.9),("Xiaomi",4.7),("Apple",3.9)],"M","Omdia India Q3 2026 (Nov 2026)"),
  bars("Would buy the same brand again","V",[("Google",71.5),("Apple",70.2),("Samsung",50.3)],"%",B91,limits="Single survey; sample skews online and urban."),
  bars("India revenue FY26","V",[("Samsung India",111183),("Apple India",104000)],"₹ Cr","RoC filings via Tofler/Entrackr (Nov 2026)",limits="Different product mixes; indicative only."),
  table("Competitor benchmarks","V",[("label","Competitor"),("arena","Arena"),("signal","Latest signal"),("s","Source")],[
   {"label":"Apple","arena":"Premium phones","signal":"India FY26 revenue +31%, profit ₹5,311 Cr","s":"Entrackr Nov 2026"},
   {"label":"vivo","arena":"India mass/mid","signal":"16% India share, 1 pt behind Samsung","s":"Counterpoint Q3 2026"},
   {"label":"Xiaomi","arena":"Value phones","signal":"Price hikes ~10% vs Samsung ~5.4% (Nov 2026)","s":"Press, Nov 2026"},
   {"label":"Google Pixel","arena":"AI phones","signal":"AI satisfaction 63.8% vs Samsung 42.7%","s":"91mobiles 2026"},
   {"label":"TCL","arena":"TVs","signal":"13.8% vs Samsung 13.7% LCD units (Jun 2026)","s":"Omdia"},
   {"label":"CXMT","arena":"DRAM","signal":"9% DRAM share and rising","s":"TrendForce"}],"Samsung Data Register (Notion)",span=2),
  {"type":"swot","title":"Samsung SWOT","cls":"H","span":2,"s":["#1 DRAM maker (38%) in a memory boom","#1 India phone share and widest offline reach","Interbrand #5 global brand ($105.2B)"],
   "w":["Devices loss-making in Q3 2026 (DX −₩0.8T)","Loyalty 50.3% vs Apple 70.2%","Galaxy AI satisfaction trails Google"],
   "o":["Ownership confidence: updates, repair, resale","Premium upgraders leaving Android","Use memory profits to fund device trust"],
   "t":["Apple growing 31% in India","Component costs up ~300% squeeze mid-range","Chinese brands on price; TCL on TV units"],"source":"Samsung workbook Phase 3 (Notion, Dec 2026)","method":"Analyst synthesis of Phase 1-3 evidence."}]})
tabs.append({"id":"customers","label":"Customer Analytics","status":"partial","intro":"Desk evidence only: survey and interviews have not been run. Owners are keeping phones longer and care more about repair and trust than new AI features.",
 "blocks":[{"type":"kpis","items":[kp("Samsung ownership (survey)","V","20.1%",B91),kp("Next-phone intent Samsung","V","20.5%",B91),
   kp("Phones older than 2 years","V",">50%","MySmartPrice user survey (2026)"),kp("Gen Z who say AI matters","V","72%","CyberMedia Research (2026)"),
   kp("Want AI transparency","V","82%","CyberMedia Research (2026)"),kp("Display share of repairs","V","31%","Counterpoint (Xiaomi-commissioned, 2026)","43% call repair costly")]},
  bars("Pain point scores (hypothesis, 1-5)","H",[("Repair is slow or costly",4.4),("Phone slows down after 2 years",4.2),("Paying more each upgrade",4.1),("Unsure how long updates last",3.8),("AI features feel gimmicky",3.5),("Bloatware and ads",3.3)],"/5","Samsung workbook Phase 4 (Notion, Dec 2026)",method="Hypothesised from desk evidence; to be scored in the survey."),
  {"type":"heatmap","title":"Ownership worry curve (hypothesis)","cls":"H","span":2,"rowHead":"Stage","cols":["Worry (1-3)"],"rowLabels":["Compare and buy","First month","Year 1-2","Something breaks","Year 3+ (slow, updates?)","Resell / upgrade"],"values":[[2],[1],[1],[3],[3],[2]],"method":"Hypothesised scores from the Phase 4 journey map."},
  text("Core problem and opportunity space","H",[("Core problem:","I'm paying more and keeping my phone longer, so I need to know it will stay good and get fixed fast if it doesn't.","H"),("Opportunity:","ownership confidence across a 4-5 year life.","H"),("Proto-personas:","Long-Haul Owner, Upgrade Weigher, AI-Curious Student, Household Buyer (not yet validated).","H")])]})
for i,l,t in [("strategy","Product Strategy","Opportunity scoring and the product pick (Phases 5-6)."),("roadmap","Product Roadmap","PRD, RICE backlog and phased roadmap (Phase 7)."),("ai","AI Architecture","Architecture, evals and responsible-AI guardrails, only where AI adds value (Phase 8).")]:
    tabs.append({"id":i,"label":l,"status":"planned","intro":"","blocks":[planned(t)]})
tabs.append({"id":"financial","label":"Financial Model","status":"partial","intro":"Group profit swings with memory prices. Devices carry the brand but not the profit.",
 "blocks":[table("Q3 2026 operating profit by division","V",[("label","Division"),("rev","Revenue"),("op","Operating profit")],[
   {"label":"DS (chips)","rev":"see release","op":"₩106.5T"},{"label":"MX/NW (phones, networks)","rev":"₩37.7T","op":"−₩0.6T"},
   {"label":"VD/DA (TV, appliances)","rev":"₩13.9T","op":"−₩0.2T"},{"label":"SDC (display)","rev":"₩8.0T","op":"₩1.1T"},{"label":"Group","rev":"₩195.3T","op":"₩107.4T"}],Q3,span=2),
  bars("FY2025 group results","V",[("Revenue",333.6),("Operating profit",43.6),("R&D",37.7)],"₩ T",FY),
  table("Samsung India FY26","V",[("label","Line"),("v","Value"),("s","Source")],[
   {"label":"Revenue","v":"₹1,11,183 Cr (+1.2%)","s":"RoC"},{"label":"Net profit","v":"₹7,228 Cr (−36%)","s":"RoC"},
   {"label":"Mobile revenue","v":"₹81,472 Cr","s":"RoC"},{"label":"Appliances","v":"₹12,241 Cr","s":"RoC"},{"label":"TV","v":"₹8,056 Cr","s":"RoC"},
   {"label":"Exports","v":"₹41,069 Cr","s":"RoC"},{"label":"Advertising","v":"₹3,851 Cr (−11.9%)","s":"RoC"},{"label":"Royalty to parent","v":"₹3,474 Cr","s":"RoC"}],SIE),
  table("Capital and returns","V",[("label","Measure"),("v","Value"),("s","Source")],[
   {"label":"Capex FY2026 (plan)","v":"~₩84.4T","s":"Company guidance"},{"label":"Shareholder returns programme","v":"₩90-110T","s":"Company announcement"},
   {"label":"Q3 2026 OP margin","v":"55.0% (calculated)","s":"₩107.4T / ₩195.3T"}],"Samsung Data Register (Notion)",span=2)]})
tabs.append({"id":"analytics","label":"Product Analytics","status":"planned","intro":"","blocks":[planned("North Star, KPI tree and experiment design (Phase 11).")]})
tabs.append({"id":"recs","label":"Recommendations","status":"planned","intro":"","blocks":[planned("Executive recommendations and trade-offs (Phase 12).")]})
tabs.append({"id":"autopsy","label":"Brand Autopsy","status":"ready","intro":"Opinion section from the Samsung Brand Autopsy (Notion). Overall 6.8/10.",
 "blocks":[text("Verdict and hot takes (HT116-HT120)","O",[("Verdict:","wins on reach and components, loses on ownership. Half its buyers don't come back; the fix is making a pricier Galaxy feel safe to own for four years.","O"),
   ("HT116:","Samsung isn't a phone company any more. In Q3 2026 chips made 99.2% of its operating profit; Galaxy is the world's most famous loss leader.","O"),
   ("HT117:","The AI boom is Samsung's best friend and its phone division's worst enemy: memory costs up ~300% made Samsung rich and every Galaxy A pricier.","O"),
   ("HT118:","Samsung is #1 in India and still losing: rebuy 50.3% vs Apple 70.2%, and Apple India grew 31% vs Samsung's 1.2%.","O"),
   ("HT119:","400 million Galaxy AI devices is a vanity metric. Users rate it 42.7% vs Google's 63.8%.","O"),
   ("HT120:","The next phone war in India is fought in year three. The brand that owns the broken-screen moment owns the rebuy.","O")],source="Samsung Brand Autopsy and Hot Takes page (Notion, Dec 2026)",span=2,quote="Wide moat on supply, narrow moat on customers."),
  {"type":"kpis","items":[kp("Overall autopsy score","O","6.8/10","Samsung Brand Autopsy (Notion, Dec 2026)"),kp("Moat","O","4/5","Samsung Brand Autopsy (Notion, Dec 2026)","wide on supply, narrow on customers"),kp("UAmore relevance","O","★★","Samsung Brand Autopsy (Notion, Dec 2026)"),kp("Interbrand brand value","V","$105.2B (#5)","Interbrand Best Global Brands 2026")]},
  bars("Analyst scorecard","O",[("Brand clarity",6),("Product innovation",8),("Marketing effectiveness",7),("Business model strength",7),("Moat / defensibility",8),("Scalability",6),("Execution quality",6)],"/10","Samsung Brand Autopsy, section 21 (Notion, Dec 2026)")]})
DATA={"name":"Samsung","focus":"Global electronics and memory (with an India lens)","accent":"#1428A0","theme":theme,"asOf":U,
 "entities":["Samsung","Apple","vivo","OPPO","Xiaomi","Google Pixel","TCL","CXMT"],
 "disclosure":"Independent case study by Priya Garg. Not affiliated with, endorsed by or based on confidential information from Samsung Electronics. Figures marked Verified come from public sources named under each chart. No AI backend is connected to this dashboard; nothing here is AI-generated at runtime.",
 "tabs":tabs}
open("/home/user/samsung/gen/SamsungData.tsx","w").write("// Samsung dashboard data (generated). V verified, C calculated, S simulated, H hypothesis, O opinion.\n// Source: Samsung Product Intelligence Workbook in Notion (Phases 1-4, Data Register) and Samsung Brand Autopsy (Dec 2026).\nexport const SAMSUNG: any = "+json.dumps(DATA,ensure_ascii=False,indent=1)+"\n")
# PM tabs
C="Galaxy Ownership Promise"
def cards(title,cs,sub=None,cls="H"):
    d={"type":"cards","span":2,"title":title,"cls":cls,"cards":[dict(head=h,tag=t,body=b,bullets=bl,cls=c,**({"status":s} if s else {})) for h,t,b,bl,c,s in cs],"source":SRC,"updated":U}
    if sub: d["sub"]=sub
    return d
def F(k,v): return {"k":k,"v":v}
stages=[("Conceive","now","Turn the core problem into a concept. Problem: “I'm paying more and keeping my phone longer, so I need to know it will stay good and get fixed fast.” Concept: "+C+": a published promise per Galaxy model (years of OS and security updates, battery health floor, repair turnaround, guaranteed trade-in value), tracked in the Samsung Members app. The non-AI promise ships before any AI layer.",
  [F("Inputs",["Phases 1-4 desk research (done)","Loyalty 50.3% vs Apple 70.2%",">50% of phones older than 2 years"]),F("Owner",["Product lead, MX India"]),F("Exit gate",["Problem confirmed by >40% of surveyed owners"]),F("Metrics",["Problem incidence","Willingness to switch"])]),
 ("Plan","next","Size the opportunity, write the PRD, agree service SLAs with Samsung Care+ and authorised service centres.",[F("Owner",["PM + service ops"]),F("Exit gate",["Phase 5 scoring ranks it top-2"]),F("Metrics",["RICE score","Cost per promise"])]),
 ("Develop","later","Promise page per model, repair-tracker in Samsung Members, trade-in value lock, pickup-and-drop booking.",[F("Owner",["Members app squad"]),F("Exit gate",["Beta in 2 cities"]),F("Metrics",["Repair turnaround days"])]),
 ("Test","later","A/B test in India: promise shown at purchase vs control; measure conversion and 12-month rebuy intent.",[F("Owner",["Growth + research"]),F("Exit gate",["Significant lift in conversion or intent"]),F("Metrics",["Conversion","NPS","Rebuy intent"])]),
 ("Launch","later","Galaxy S and A series in India first, retail staff trained, promise on box and store shelf.",[F("Owner",["Marketing + retail"]),F("Exit gate",["Service SLA met for 90 days"]),F("Metrics",["Share in ₹30k+ band"])]),
 ("Deliver","later","Run service SLAs, publish a quarterly promise scorecard.",[F("Owner",["Service ops"]),F("Exit gate",["SLA ≥95%"]),F("Metrics",["Claims honoured %"])]),
 ("Retire","later","Fold into standard warranty once rivals match it, or retire tiers that do not move rebuy.",[F("Owner",["Portfolio council"]),F("Exit gate",["No measurable lift for 2 quarters"]),F("Metrics",["Cost vs retention"])])]
PM=[
 {"id":"pm-lifecycle","group":"Product management","label":"Product Lifecycle","status":"ready","intro":"End-to-end lifecycle for the working concept, "+C+" (a hypothesis until Phase 5 scoring): conceive, plan, develop, test, launch, deliver, retire. Then where each part of Samsung's portfolio sits on the product life cycle.",
  "blocks":[{"type":"stages","span":2,"title":"Lifecycle plan: "+C,"sub":"Click a stage for activities, owners, exit gate and metrics","cls":"H","stages":[{"name":n,"status":s,"what":w,"cls":"H","fields":f} for n,s,w,f in stages]},
   {"type":"plc","span":2,"title":"Samsung portfolio on the product life cycle","sub":"Placement is analyst judgement from reported results; hover a dot for the move","cls":"C","items":[
    {"name":"Memory (DRAM/HBM)","short":"Memory","stage":"Growth","t":0.7,"note":"₩106.5T OP in Q3 2026","move":"Fund capacity, win HBM","cls":"V"},
    {"name":"Galaxy S / Fold","short":"Galaxy S","stage":"Maturity","note":"Premium share under Apple pressure","move":"Win on ownership trust","cls":"C"},
    {"name":"Galaxy A / M (India)","short":"Galaxy A","stage":"Decline","t":0.2,"note":"Sub-₹20k market −47%","move":"Trim SKUs, protect margin","cls":"C"},
    {"name":"Galaxy AI","short":"AI","stage":"Introduction","t":0.7,"note":"~400M devices, 42.7% satisfaction","move":"Fix quality before reach","cls":"V"},
    {"name":"TVs","short":"TV","stage":"Maturity","t":0.8,"note":"29.1% value share; TCL ties on units","move":"Premium OLED, cut low end","cls":"V"},
    {"name":"Appliances (India)","short":"Appliances","stage":"Growth","t":0.3,"note":"₹12,241 Cr FY26","move":"Bundle with service","cls":"V"}],"source":SRC,"updated":U}]},
 {"id":"pm-upstream","group":"Product management","label":"Portfolio & Upstream Strategy","status":"ready","intro":"Upstream product management: where to play, which bets to fund and how the concept fits the portfolio.",
  "blocks":[text("Strategic frame","H",[("Where to play:","₹30k+ Galaxy buyers in India who keep phones 3+ years.","H"),("How to win:","service network and memory profits no Android rival can match, turned into a visible promise.","H"),("What not to do:","another AI assistant launch before fixing trust in the ones shipped.","C")]),
   table("Portfolio role","C",[("label","Business"),("role","Role"),("kpi","KPI to watch")],[{"label":"Memory","role":"Group profit","kpi":"DRAM price, HBM share"},{"label":"Galaxy phones","role":"Brand and ecosystem","kpi":"Rebuy rate, premium share"},{"label":"TV and appliances","role":"Home ecosystem","kpi":"Margin, attach rate"},{"label":"Services (Care+, Members)","role":"Retention","kpi":"Repair turnaround, NPS"}],SRC),
   cards("New product concepts to grow profit",[("Galaxy Ownership Promise","Lead concept · trust","Published update, battery, repair and trade-in promise per model.",["Lever: premium conversion and rebuy","Evidence: loyalty 50.3% vs 70.2%","Risk: service cost"],"H",None),
    ("Repair Fast Lane","Service","Pickup-and-drop with a 48-hour turnaround target in metro India.",["Lever: NPS","Evidence: 43% call repair costly","Risk: parts supply"],"H",None),
    ("Galaxy AI quality reset","AI","Fewer, better AI features with clear on-device privacy labels.",["Lever: satisfaction","Evidence: 82% want transparency","Risk: feature cuts read as retreat"],"H",None)],sub="Each states the profit lever, evidence and risk"),
   cards("Does it need AI?",[("Ownership promise","No AI","Policy, service SLAs and a tracker page.",["Ship first"],"H","done"),("Repair triage","Some AI","Photo-based damage triage to quote and book faster.",["Human confirms quote"],"H",None),("Battery and slowdown alerts","Mostly rules","Device telemetry with simple thresholds.",["AI only for tips"],"H",None)],sub="Decision gate for each concept")]},
 {"id":"pm-downstream","group":"Product management","label":"Downstream: GTM, Sales & Ops","status":"ready","intro":"Downstream product management: launch, positioning, pricing, sales enablement and operations for the ownership promise.",
  "blocks":[cards("Go-to-market",[("Positioning","Message","'Buy once. Keep it great for years.'",["Proof: promise scorecard","Channel: store shelf and box"],"H",None),("Pricing","Free tier + Care+","Promise free on S and A5x series; Care+ upsell for accidental damage.",["Monetise via mix and attach"],"H",None),("Launch","Staged","Metro India → all India → global.",["Holdout throughout"],"H",None)]),
   cards("Sales and retail enablement",[("Retail staff","Enablement","Explain the promise in 30 seconds at the counter.",["Training, shelf talkers"],"H",None),("E-commerce partners","Listings","Promise badge on Amazon and Flipkart listings.",["Same terms online and offline"],"H",None)]),
   table("Operations runbook","H",[("label","Area"),("own","Owner"),("m","Metric")],[{"label":"Repair SLAs","own":"Service ops","m":"Turnaround days, first-time fix"},{"label":"Parts","own":"Supply chain","m":"Display and battery stock cover"},{"label":"Updates","own":"Software","m":"Patch on time %"},{"label":"Trade-in","own":"Partnerships","m":"Promised vs paid value"}],SRC,span=2)]},
 {"id":"pm-systems","group":"Product management","label":"Internal & External Products","status":"ready","intro":"The internal systems (HRIS, CRM, ERP) and external platforms the concept depends on. Names are public or generic; Samsung's internal tools are not public.",
  "blocks":[cards("Internal products",[("HRIS","People","Staffing service centres and training retail staff.",["Hiring for service technicians"],"H",None),("CRM","Customers","Samsung account, Members app and service tickets.",["Single owner view per device"],"H",None),("ERP","Finance and supply","Parts inventory, warranty cost and trade-in liabilities.",["Measures promise cost"],"H",None)]),
   cards("External products and platforms",[("Samsung Members","Owners","Where the promise tracker lives.",[],"H",None),("Samsung Care+","Service","Paid protection plan upsell.",[],"H",None),("Authorised service centres","Partners","Deliver the repair SLA.",[],"H",None),("Marketplaces","Retail","Amazon and Flipkart listings carry the badge.",[],"H",None)])]},
 {"id":"pm-voc","group":"Product management","label":"Voice of Customer & Research","status":"ready","intro":"What owners say today (desk evidence), and the research plan that will confirm or kill the concept.",
  "blocks":[text("What we hear","V",[("Owners:",">50% keep phones over 2 years (MySmartPrice); 43% call repair costly (Counterpoint, Xiaomi-commissioned).","V"),("Loyalty:","50.3% would rebuy Samsung vs 70.2% Apple (91mobiles).","V"),("AI:","42.7% satisfied with Galaxy AI vs 63.8% for Google (91mobiles).","V")]),
   table("Research plan (not yet run)","H",[("label","Method"),("n","Sample"),("q","Key question")],[{"label":"Survey","n":"400 (India, ₹20k+ owners)","q":"How long will you keep your next phone, and what worries you?"},{"label":"Interviews","n":"12","q":"Walk me through your last repair"},{"label":"Service audit","n":"10 centres","q":"Real turnaround and cost for a screen repair"},{"label":"Switcher interviews","n":"6 (Samsung → Apple)","q":"What made you leave?"}],SRC,span=2),
   cards("Hypotheses to validate",[("H1","Problem","Owners worry about durability and repair more than features.",["Kill if <40% rank it top-3"],"H",None),("H2","Value","A visible promise lifts premium conversion.",["Kill if no lift in A/B"],"H",None),("H3","Business","Service cost is below the margin from extra rebuy.",["Kill if cost > 50% of uplift"],"H",None)])]},
 {"id":"pm-brief","group":"Product management","label":"Roadmap Brief & Risk","status":"ready","intro":"One-page roadmap brief and risk register for the ownership promise. Everything here is a plan, not a result.",
  "blocks":[cards("Roadmap brief",[("Now (0-3 months)","Discover","Run survey, interviews and service audit.",["Draft promise terms per model"],"H","now"),("Next (3-9 months)","Build","Promise tracker in Members; Repair Fast Lane pilot in 2 metros.",[],"H","next"),("Later (9-18 months)","Scale","All India, then global Galaxy S launch.",[],"H","later")]),
   table("Risk register","H",[("label","Risk"),("l","Likelihood"),("i","Impact"),("m","Mitigation")],[{"label":"Service cost overruns","l":"Medium","i":"High","m":"Cap tiers; model claims rate first"},{"label":"Partners miss SLA","l":"High","i":"High","m":"Pilot in 2 metros; penalties and incentives"},{"label":"Rivals copy","l":"Medium","i":"Medium","m":"Lean on service network scale"},{"label":"Promise read as marketing","l":"Medium","i":"Medium","m":"Publish a quarterly scorecard"}],SRC,span=2),
   cards("Trade-offs documented",[("Cost vs loyalty","Core trade-off","Service spend now for rebuy later.",[],"H",None),("India vs global","Focus","India first for scale of service network.",[],"H",None)])]},
 {"id":"pm-personas","group":"Product management","label":"Customer Personas","status":"ready","intro":"Proto-personas from desk research. Names are illustrative; they will be rebuilt from survey and interview data.",
  "blocks":[{"type":"personas","span":2,"title":"Samsung personas","cls":"H","personas":[
   {"name":"Rakesh Iyer","segment":"Long-Haul Owner","age":"41","location":"Pune","occupation":"Bank manager","income":"₹18 LPA","quote":"I'll pay for a good phone, but it has to last me four years.","personality":["Careful","Loyal if treated well"],"goals":["Phone that stays fast","Cheap, quick repair"],"dreams":"Never think about his phone","skill":3,"skillLabel":"Everyday user","frustrations":["Slowdown after 2 years","Service centre queues"],"channels":["Samsung store","Flipkart"],"features":["Ownership promise","Repair Fast Lane"],"satisfaction":["Kept his last Galaxy 4 years"],"build":["Promise tracker + pickup repair"],"cls":"H","basis":"Desk research proto-persona (not validated)"},
   {"name":"Ananya Sharma","segment":"Upgrade Weigher","age":"29","location":"Bengaluru","occupation":"Product designer","income":"₹26 LPA","quote":"Everyone at work has moved to iPhone. Give me a reason to stay.","personality":["Status-aware","Researches a lot"],"goals":["Premium feel","Good resale"],"dreams":"Best camera without the Apple tax","skill":5,"skillLabel":"Power user","frustrations":["Resale value drops fast","AI features feel half-done"],"channels":["YouTube reviews","Amazon"],"features":["Trade-in value lock","Galaxy AI quality reset"],"satisfaction":["Loves the Fold hinge"],"build":["Guaranteed trade-in value"],"cls":"H","basis":"Desk research proto-persona (not validated)"},
   {"name":"Kabir Khan","segment":"AI-Curious Student","age":"20","location":"Lucknow","occupation":"Engineering student","income":"Family-funded, ₹25k budget","quote":"I want the AI stuff, but only if it actually works.","personality":["Curious","Price-sensitive"],"goals":["AI tools for study","EMI-friendly price"],"dreams":"A flagship-feel phone on a budget","skill":4,"skillLabel":"Frequent user","frustrations":["AI locked to expensive models","Bloatware"],"channels":["Instagram","Offline retailer"],"features":["Galaxy A with core AI"],"satisfaction":["Likes Samsung display"],"build":["Clear AI labels"],"cls":"H","basis":"Desk research proto-persona (not validated)"},
   {"name":"Meena Reddy","segment":"Household Buyer","age":"47","location":"Hyderabad","occupation":"School teacher","income":"₹9 LPA","quote":"I buy the TV, the fridge and the phones. I need one service number that works.","personality":["Practical","Trusts big brands"],"goals":["Reliable appliances","One service contact"],"dreams":"No repair headaches at home","skill":2,"skillLabel":"Basic user","frustrations":["Separate service for each product","Long waits"],"channels":["Local dealer","Samsung store"],"features":["Household promise bundle"],"satisfaction":["Samsung fridge 8 years"],"build":["One promise across devices"],"cls":"H","basis":"Desk research proto-persona (not validated)"}]}]}]
open("/home/user/samsung/gen/SamsungPM.tsx","w").write("// Product-management lifecycle tabs for Samsung (generated). V verified, C calculated, S simulated, H hypothesis.\n// Independent case study by Priya Garg. Not affiliated with Samsung. Concepts and proto-personas are hypotheses from desk research until Phase 5 and primary research are run.\nexport const SAMSUNG_PM: any[] = "+json.dumps(PM,ensure_ascii=False,indent=1)+"\n")
print("ok")
