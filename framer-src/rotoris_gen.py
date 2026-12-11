# Generates RotorisData.tsx (base dashboard data) for Framer project 3McSc5OP62glcWa7HlY1.
import json
U="10 Dec 2026"
def kp(l,c,v,n="",t=None,s=""):
    x={"label":l,"cls":c,"value":v,"note":n,"source":s}
    if t: x["tone"]=t
    return x
def it(h,b,c): return {"head":h,"body":b,"cls":c}
D={
"name":"Rotoris","focus":"Indian luxury watches (invite-only D2C)","accent":"#9C7A3C",
"theme":{"fontImport":"https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Inter:wght@400;500;600&display=swap",
 "headFont":"'Cormorant Garamond', Georgia, serif","bodyFont":"'Inter', system-ui, sans-serif",
 "colors":{"cream":"#F6F3EE","paper":"#FFFFFF","sand":"#EAE3D8","forest":"#141414","deep":"#0B0B0B","terra":"#9C7A3C","terraL":"#C9A96A","sage":"#6E6A64","rule":"#E2DACD","calc":"#4F6A8C","faint":"#F3ECDF","heatRgb":"156,122,60","side":"#0B0B0B"},
 "palette":["#9C7A3C","#141414","#4F6A8C","#C9A96A","#8A8580","#2E6B5A","#7A1E2C","#0B0B0B"],
 "wordmark":{"text":"ROTORIS","font":"'Cormorant Garamond', Georgia, serif","weight":600,"italic":False,"upper":True,"tracking":"0.28em","sideColor":"#C9A96A","bg":"#0B0B0B","color":"#C9A96A","size":40},
 "tagline":"Become more","sideAccent":"#C9A96A",
 "swatches":[{"name":"Onyx","hex":"#0B0B0B"},{"name":"Gold","hex":"#9C7A3C"},{"name":"Champagne","hex":"#C9A96A"},{"name":"Stone","hex":"#6E6A64"},{"name":"Ivory","hex":"#F6F3EE"}],
 "type":[{"role":"Headlines","css":"'Cormorant Garamond', Georgia, serif","weight":600,"size":32,"sample":"Become more","note":"Free high-contrast serif close to Rotoris's luxury display type."},
         {"role":"Body","css":"'Inter', system-ui, sans-serif","weight":400,"size":16,"sample":"Numbered. Invite-only.","note":"Neutral sans for UI text."}],
 "identity":["Logo: spaced uppercase ROTORIS wordmark.","Colour: black and gold, jewellery-style product photography.","Voice: exclusive, aspirational ('Registry', 'chapters', numbered pieces).","Hex values are approximations from public touchpoints, not official specifications."]},
"asOf":U,"entities":["Rotoris","Titan","Bangalore Watch Co","Jaipur Watch Co","Swiss entry luxury","Market"],
"disclosure":"Independent case study by Priya Garg. Not affiliated with, endorsed by or based on confidential information from Rotoris. Rotoris is private and has not disclosed revenue; traction figures are company claims reported by the press. Phases 1-4 are desk research; primary research has not been run. No AI backend is connected to this dashboard.",
"tabs":[
{"id":"overview","label":"Executive Overview","status":"ready","intro":"Rotoris launched in Feb 2026 selling numbered watches through an invite-only Registry. It has created strong demand and raised ~$11.5M, but revenue is undisclosed and its movements are Japanese at luxury prices. Phases 1-4 are done as desk research; no product is proposed until Phase 5.",
 "blocks":[{"type":"brandkit","span":2,"title":"Brand kit","sub":"Colours and type approximated from public brand touchpoints","cls":"C","source":"rotoris.com (Dec 2026)","updated":U},
  {"type":"kpis","items":[kp("First edition","V","2,100 pcs","'sold out within days' (company claim)",None,"YourStory, 27 Oct 2026"),
   kp("Registry sign-ups","V","~1 lakh","sign-up ≠ purchase (Open)",None,"Inc42, 27 Oct 2026"),
   kp("Overseas demand","V","~40%","US, Dubai, Australia (claim)","good","Inc42, 27 Oct 2026"),
   kp("Allocation ratio","C","~2.1%","2,100 ÷ 1 lakh",None,"Our calculation"),
   kp("Funding raised","V","~$11.5M","seed $3M + Blume Series A $8.5M","good","Inc42, 27 Oct 2026"),
   kp("Revenue","V","Not disclosed","first-edition GMV est. ₹19–25 Cr (calc)","bad","Open magazine, 28 Oct 2026")]},
  {"type":"text","title":"Key findings (Phases 1-4)","cls":"V","quote":"80–90% of the emotional experience at a fraction of the cost. (Aakash Anand, on Q-MATIC)",
   "items":[it("Scarcity is the product:","1 lakh people registered for 2,100 pieces, a ~2% allocation ratio.","C"),
    it("Founder playbook:","Aakash Anand took Bella Vita's 'luxury feeling at a lower price' model up the price ladder.","V"),
    it("Value gap:","Seiko VK63 meca-quartz (Astonia, $1,610) and Miyota 82S0 (Manifesta, $1,022–1,528) at luxury prices.","V"),
    it("Tailwind:","luxury is 70% of Indian watch sales (FY25, from 48% FY20); Swiss exports to India +28.5% Jan–Sep 2026.","V"),
    it("Proof missing:","no revenue, valuation or FY26 filing yet.","V")],"source":"Rotoris workbook Phases 1-4 (Notion, Dec 2026)","updated":U}]},
{"id":"financials","label":"Company & Funding","status":"ready","intro":"No financial filings are public. This tab shows funding, observed prices and our clearly labelled estimates.",
 "blocks":[{"type":"bars","title":"Disclosed funding rounds","cls":"V","unit":"US$M","rows":[{"label":"Seed (Dec 2025)","value":3},{"label":"Series A (Oct 2026)","value":8.5}],"source":"Inc42, 27 Oct 2026","updated":U},
  {"type":"bars","title":"Observed price by collection","cls":"V","unit":"₹ '000","rows":[{"label":"Arvion (quartz)","value":57},{"label":"Manifesta (Miyota auto)","value":95},{"label":"Astonia ($1,610 ≈)","value":142},{"label":"Monarch (auto moonphase)","value":110}],"method":"Astonia converted at ₹88/$ (calculated).","source":"GhadiCode 6 Dec 2026; rotoris.com 10 Dec 2026","updated":U},
  {"type":"table","title":"Editions and estimated GMV","cls":"C","cols":[{"key":"e","label":"Edition"},{"key":"p","label":"Pieces"},{"key":"g","label":"GMV at full sell-through"}],
   "rows":[{"e":"First edition (Feb 2026)","p":"2,100","g":"~₹19–25 Cr (assumed ₹0.9–1.2L blended)"},{"e":"Manifesta 2nd edition (Nov 2026)","p":"2,645","g":"~$2.7–4.0M"}],"source":"YourStory; OneIndia 12 Nov 2026; our calculation","updated":U},
  {"type":"text","title":"Profile","cls":"V","items":[it("Founders:","Aakash Anand, Prerna Gupta, Anant Narula, Kunal Kapania; Harman Wadhwa (design).","V"),it("Model:","request → profile → approval → private purchase; Rotoris House Delhi by appointment; Mumbai and New York planned.","V"),it("Guarantee:","10-year movement guarantee.","V"),it("Data conflicts:","founding year (2025 vs 2026), HQ (Gurugram vs New Delhi), Series A size (₹70 Cr vs ₹81 Cr).","V")],"source":"Inc42; Local Samosa; Open","updated":U}]},
{"id":"market","label":"Market & Competitors","status":"ready","intro":"Luxury watches are the fastest-growing part of India's watch market. Rotoris competes on status and access, not movement credibility.",
 "blocks":[{"type":"bars","title":"TAM / SAM / SOM","cls":"C","unit":"US$M","rows":[{"label":"TAM India luxury watches (2025)","value":1800},{"label":"SAM first serious watch ₹25K–2L (H)","value":540},{"label":"SOM Rotoris FY29 (H)","value":4.5}],"method":"TAM IMARC via Inc42; SAM assumes 25–35% of TAM; SOM 0.5–1% of SAM plus overseas (hypotheses).","source":"IMARC via Inc42 (27 Oct 2026); our estimates","updated":U},
  {"type":"bars","title":"Demand signals (growth %)","cls":"V","unit":"% YoY","rows":[{"label":"Swiss exports to India H1 2026","value":31.5},{"label":"Swiss exports to India Jan–Sep 2026","value":28.5},{"label":"Titan watches Q2 FY27","value":30},{"label":"Swiss exports, global Jan–Sep","value":2.7}],"source":"FH 21 Jul 2026; Open 28 Oct 2026; Titan via Kotak Neo","updated":U},
  {"type":"table","title":"Competitor benchmark","cls":"V","cols":[{"key":"b","label":"Brand"},{"key":"p","label":"Price"},{"key":"m","label":"Movement"},{"key":"s","label":"Signal"}],
   "rows":[{"b":"Rotoris","p":"₹57K–1.1L","m":"Seiko VK63, Miyota 82S0, quartz","s":"$11.5M raised; 2,100 pcs (claim)"},{"b":"Titan","p":"₹5K–lakhs","m":"Own quartz; Swiss mech.","s":"Watches +30% Q2 FY27"},{"b":"Bangalore Watch Co","p":"~₹1–1.5L","m":"Swiss automatic","s":"30+ countries, bootstrapped"},{"b":"Jaipur Watch Co","p":"n/a","m":"n/a","s":"₹2.4 Cr angel (2024)"},{"b":"Argos","p":"₹15–50K band","m":"n/a","s":"FY25 rev ₹25.64 Cr"},{"b":"Tissot / Longines / Rado","p":"₹30K–3L","m":"Swiss","s":"Cheaper under India–EFTA"}],"source":"Inc42 19 May 2026; Open 28 Oct 2026","updated":U},
  {"type":"text","title":"Five forces (summary)","cls":"H","items":[it("Rivalry:","high; Swiss entry luxury gets cheaper as EFTA duties fall.","H"),it("Substitutes:","high; pre-owned Swiss, smartwatches, jewellery.","H"),it("New entrants:","high; the microbrand playbook is cheap to copy.","H")],"source":"Phase 2 analysis","updated":U}]},
{"id":"digital","label":"Digital & Marketing","status":"ready","intro":"Rotoris's growth engine is scarcity plus celebrity and founder networks.",
 "blocks":[{"type":"text","title":"What drives demand","cls":"V","items":[it("Celebrity wrists:","Vivek Oberoi (investor/partner), Tanmay Bhat, Rahul Dua, Rannvijay Singha.","V"),it("F1 moment:","Kush Maini wore the Astonia in the Melbourne paddock, Mar 2026 (not a sponsorship).","V"),it("Watches & Wonders:","Geneva debut, 2026.","V"),it("Founder network:","30+ founders invested (Mamaearth, Noise, Snitch, Shiprocket).","V"),it("Press cadence:","frequent ANI press-release stories read as placed content.","H")],"source":"Digit 7 Mar 2026; Local Samosa 27 Mar 2026; ThePrint/ANI; Outlook Business","updated":U},
  {"type":"text","title":"Website and gaps","cls":"V","items":[it("rotoris.com:","Registry, Access pass, USD pricing, many models out of stock.","V"),it("Not yet measured:","social follower counts, sentiment, traffic.","V")],"source":"rotoris.com (10 Dec 2026)","updated":U}]},
{"id":"customers","label":"Customer Discovery","status":"ready","intro":"Desk evidence only; personas are proto-personas until surveys and interviews run.",
 "blocks":[{"type":"kpis","items":[kp("Purchase cycle","V","5–7 yrs","repeat is hard","bad","Arjun Vaidya via Inc42"),kp("Non-metro online luxury buyers","V",">60%","","good","A&M via Inc42"),kp("First-serious-watch band","V","₹25K–2L","Rotoris sits inside it",None,"Inc42, 19 May 2026")]},
  {"type":"bars","title":"Pain-point severity (hypothesis scores)","cls":"H","unit":"/10","rows":[{"label":"Can't justify price vs Swiss/Japanese","value":8.5},{"label":"Unknown resale value","value":7.5},{"label":"Service confidence","value":7.0},{"label":"Registry approval friction","value":6.5},{"label":"Can't try on (one space)","value":6.0}],"method":"Analyst scoring from desk evidence.","limits":"Not survey data.","source":"Rotoris Phase 4 (Notion)","updated":U},
  {"type":"text","title":"Problem statement","cls":"H","quote":"Is a ₹1 lakh Indian watch worth it next to a Tissot, a Seiko or a pre-owned Swiss one?","paras":["Buyers drawn in by status and scarcity can't confidently judge value, and nothing after purchase (resale, trade-up) protects the decision. AI is mostly not needed: transparency, service and resale guarantees come first."],"source":"Rotoris Phase 4 (Notion)","updated":U}]},
{"id":"next","label":"Strategy & Roadmap","status":"planned","intro":"Phases 5-12 start after primary research.","blocks":[{"type":"planned","title":"Planned","text":"Opportunity scoring, the product pick and the business case will appear here once Phases 5-12 are done."}]},
{"id":"autopsy","label":"Brand Autopsy","status":"ready","intro":"Priya's opinionated verdict, from the full Brand Autopsy in Notion.",
 "blocks":[{"type":"text","span":2,"title":"Verdict and hot takes","cls":"O","quote":"6.4 / 10. The best demand-creation launch in Indian luxury this year, and an unproven luxury brand.",
  "items":[it("Moat:","narrow (2/5): Registry community and founder network, not product or heritage.","O"),
   it("HT126:","Rotoris didn't sell 2,100 watches. It sold 2,100 memberships with a watch attached.","O"),
   it("HT127:","Bella Vita sold an ₹8,000 feeling for ₹499. Rotoris sells a ₹10 lakh feeling for ₹1 lakh.","O"),
   it("HT129:","The first great Indian luxury brand may be built for NRIs and sold back to India.","O"),
   it("HT130:","Scarcity works exactly as long as you sell out; the 2,645-piece second edition is the real test.","O"),
   it("UAmore relevance:","★★★★★: scarcity, membership and honest 'what's inside' transparency apply directly.","O")],"source":"Rotoris — Brand Autopsy (Notion, Dec 2026)","updated":U}]}
]}
open("framer-src/RotorisData.tsx","w").write("// Rotoris base dashboard data (generated by rotoris_gen.py). V verified, C calculated, S simulated, H hypothesis, O opinion.\nexport const ROTORIS: any = "+json.dumps(D,ensure_ascii=False,indent=1)+"\n")
