import json, os
U="10 Dec 2026"
SRC_FIN="Honasa Q2 FY27 results (6 Nov 2026), Annual Report FY26 (3 Sep 2026), Screener.in (4 Dec 2026)"
SRC_WB="Mamaearth workbook Phases 1-4 (Notion, Dec 2026)"
def V(**k): return {**k,"updated":U}
theme={
 "fontImport":"https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800&display=swap",
 "headFont":"'Nunito', system-ui, sans-serif","bodyFont":"'Nunito', system-ui, sans-serif",
 "colors":{"cream":"#F2F9FB","paper":"#FFFFFF","sand":"#E0EFF3","forest":"#0B4F6C","deep":"#06283D","terra":"#00A0DC","terraL":"#7FD0EE","sage":"#4F6B75","rule":"#D6E8EC","calc":"#5B8C5A","faint":"#EAF6F9","heatRgb":"0,160,220","side":"#06283D"},
 "palette":["#00A0DC","#0B4F6C","#78B142","#5B8C5A","#F2A541","#7FD0EE","#9AA9AF","#06283D"],
 "wordmark":{"text":"mamaearth","font":"'Nunito', system-ui, sans-serif","weight":800,"italic":False,"upper":False,"tracking":"-0.01em","sideColor":"#00A0DC","bg":"#00A0DC","color":"#FFFFFF","size":44},
 "tagline":"Goodness Inside","sideAccent":"#00A0DC",
 "swatches":[{"name":"Mamaearth Blue","hex":"#00A0DC"},{"name":"Deep Teal","hex":"#0B4F6C"},{"name":"Ink","hex":"#06283D"},{"name":"Leaf Green","hex":"#78B142"},{"name":"Sky","hex":"#7FD0EE"},{"name":"Mist","hex":"#F2F9FB"}],
 "type":[{"role":"Headlines","css":"'Nunito', system-ui, sans-serif","weight":800,"size":30,"sample":"Goodness Inside","note":"Nunito is a free rounded sans close to Mamaearth's friendly pack type."},{"role":"Body","css":"'Nunito', system-ui, sans-serif","weight":400,"size":16,"sample":"Toxin-free, nature-based care","note":"Same family for UI text."}],
 "identity":["Logo: lowercase rounded 'mamaearth' wordmark.","Colour: sky blue with leaf green accents on white packs; ingredient colours per range (rice, onion, vitamin C).","Voice: warm, caring, reassuring, parent-like.","Hex values are approximations from public packs and site, not official specifications."]}
overview={"id":"overview","label":"Executive Overview","status":"ready",
 "intro":"Mamaearth is the flagship of Honasa Consumer, India's largest listed D2C-born beauty company (7 brands). Honasa is growing fast and profitably after rebuilding its offline distribution; the Mamaearth brand itself grows slower than its younger siblings. Honasa does not disclose Mamaearth-only revenue, so all P&L figures here are group figures unless stated. Phases 1-4 are done as desk research.",
 "blocks":[
  V(type="brandkit",span=2,title="Brand kit",sub="Colours and type approximated from public brand touchpoints",cls="C",source="Public website, app and packs (Dec 2026)"),
  {"type":"kpis","items":[
   {"label":"Honasa revenue FY26","cls":"V","value":"₹2,392 Cr","note":"+15.7% YoY","tone":"good","source":SRC_FIN},
   {"label":"Revenue Q2 FY27","cls":"V","value":"₹731 Cr","note":"+35.9% YoY","tone":"good","source":SRC_FIN},
   {"label":"EBITDA margin Q2 FY27","cls":"V","value":"12.7%","note":"₹93 Cr","source":SRC_FIN},
   {"label":"Gross margin Q2 FY27","cls":"V","value":"69.9%","source":SRC_FIN},
   {"label":"Ad spend, % of revenue","cls":"V","value":"33.4%","note":"Q2 FY27, ₹245 Cr","tone":"bad","source":SRC_FIN},
   {"label":"Market cap","cls":"V","value":"₹18,099 Cr","note":"4 Dec 2026, ₹555/share","source":"Screener.in (4 Dec 2026)"}]},
  V(type="xy",title="Honasa revenue and profit, FY22-FY26",cls="V",labels=["FY22","FY23","FY24","FY25","FY26"],series=[{"name":"Revenue ₹ Cr","values":[943,1493,1920,2067,2392]},{"name":"PAT ₹ Cr","values":[14,-151,111,73,200]}],unit="₹ Cr",source="Honasa annual reports FY22-FY26; FY23 loss includes Momspresso write-down",def_="Consolidated revenue from operations and profit after tax"),
  V(type="text",title="Key findings (Phases 1-4)",cls="V",quote="I can't tell if this will work for my concern; every brand claims the same thing.",
   items=[{"head":"Group vs flagship:","body":"Honasa grew 35.9% in Q2 FY27, but Mamaearth grows in the high teens while younger brands grow >45%.","cls":"V"},
          {"head":"Flagship size:","body":"Mamaearth is an estimated ₹1,200-1,400 Cr of TTM revenue (calculated by subtraction; wide band).","cls":"C"},
          {"head":"Distribution reset paid off:","body":"Project Neev took Mamaearth to 3.2 lakh outlets (+26%); offline is 32% of revenue and quick commerce ~10%.","cls":"V"},
          {"head":"Proof beats story:","body":"90% of Indian buyers prefer clinical evidence and 75% think brands look alike (1Lattice/EVERQ, Nov 2026).","cls":"V"},
          {"head":"Caveat:","body":"Honasa does not disclose Mamaearth-only revenue, repeat rates or CAC.","cls":"V"}],
   source=SRC_WB),
  V(type="text",title="Executive recommendation",cls="H",paras=["Give Mamaearth a proof story, not a new slogan: put simple test results for the top 10 SKUs on pack and on quick-commerce tiles. This is non-AI and should ship first.","Then test a neutral concern-to-routine check that can recommend Mamaearth, The Derma Co or Aqualogica, built on Honasa's existing data stack. Product selection waits for Phase 5 and primary research."],source=SRC_WB)]}
market={"id":"market","label":"Market Intelligence","status":"ready",
 "intro":"India beauty and personal care (BPC) is large and growing fast, and the growth is shifting online and into quick commerce. Honasa sizes its own serviceable market at about ₹50,000 Cr across its focus categories.",
 "blocks":[
  {"type":"kpis","items":[
   {"label":"India BPC market FY25","cls":"V","value":"$23B","source":"Redseer (30 Mar 2026)"},
   {"label":"India BPC 2030","cls":"V","value":"$40B","note":"forecast","source":"Redseer (30 Mar 2026)"},
   {"label":"Honasa SAM (focus categories)","cls":"V","value":"~₹50,000 Cr","note":"company-reported","source":"Honasa FY26 annual report"},
   {"label":"Honasa share of SAM","cls":"C","value":"~5%","note":"TTM ₹2,746 Cr / ₹50,000 Cr","source":"Calculated"}]},
  V(type="bars",title="India BPC market size",cls="V",unit="$B",rows=[{"label":"FY25","value":23},{"label":"2030 (forecast)","value":40}],source="Redseer, Beauty Blitz 2030 (30 Mar 2026)"),
  V(type="xy",title="Online share of India BPC",cls="C",labels=["FY25","2030 (mid-point)"],series=[{"name":"Online share %","values":[20,36]}],unit="%",source="Redseer (Mar 2026): ~20% today, 34-38% by 2030; mid-point calculated",assumptions=["2030 value is the mid-point of a 34-38% range"]),
  V(type="bars",title="Honasa channel mix",cls="V",unit="% of revenue",rows=[{"label":"Online (marketplaces, D2C, QC)","value":68},{"label":"Offline (general + modern trade)","value":32},{"label":"of which quick commerce","value":10}],source="Honasa Q2 FY27 concall (Nov 2026); QC ~10% is approximate"),
  V(type="text",title="Market trends",cls="V",items=[{"head":"Natural → proven:","body":"buyers moving from 'free-from' claims to actives and clinical evidence (Minimalist, Derma Co, Foxtale growth)."},{"head":"Quick commerce:","body":"~15% of online beauty today, forecast 30-40% by 2030 (Redseer)."},{"head":"Tier-2/3 demand:","body":"58% of non-metro buyers say good skincare is hard to access."},{"head":"Consolidation:","body":"HUL bought Minimalist (2025); FMCG giants buying D2C brands."}],source="Redseer (Mar 2026), 1Lattice/EVERQ (Nov 2026), press")]}
comp_rows=[
 {"label":"Honasa (group)","rev":"₹2,392 Cr","period":"FY26","profit":"PAT ₹200 Cr","pos":"House of 7 brands, mass-premium"},
 {"label":"Nykaa (platform)","rev":"₹10,022 Cr","period":"FY26","profit":"Profitable","pos":"Beauty retailer + own brands"},
 {"label":"Minimalist (HUL)","rev":"₹690 Cr","period":"FY26","profit":"PAT ₹26 Cr","pos":"Actives, % on pack"},
 {"label":"Pilgrim","rev":"₹408 Cr","period":"FY25","profit":"Loss ₹69 Cr","pos":"Global ingredients, mass-premium"},
 {"label":"Plum","rev":"₹402 Cr","period":"FY25","profit":"PAT ₹25 Cr","pos":"Vegan, clean"},
 {"label":"Foxtale","rev":"₹383 Cr","period":"FY26","profit":"Loss ₹66 Cr","pos":"Science-led, ~80% Tier-2/3"},
 {"label":"Deconstruct","rev":"₹165 Cr","period":"FY26","profit":"n/a","pos":"Actives, affordable"}]
competitor={"id":"competitor","label":"Competitor Intelligence","status":"ready",
 "intro":"Mamaearth competes with evidence-led D2C brands (Minimalist, Foxtale, Deconstruct), other clean brands (Plum, Pilgrim) and FMCG majors, mostly on the same marketplace and quick-commerce screens. Honasa is 3-4x the next D2C peer by revenue.",
 "blocks":[
  V(type="table",span=2,title="Competitor benchmarks",cls="V",search=False,cols=[{"key":"label","label":"Company"},{"key":"rev","label":"Revenue"},{"key":"period","label":"Period"},{"key":"profit","label":"Profit"},{"key":"pos","label":"Positioning"}],rows=comp_rows,source="Open Magazine (21 Oct 2026), Lapaas Voice (30 Oct 2026), Entrackr (29 Sep 2025), Inc42 (3 Jan 2026), company filings",limits="Periods differ (FY25 vs FY26); Nykaa is a retailer, not a like-for-like brand."),
  V(type="bars",title="D2C beauty revenue (latest year)",cls="V",unit="₹ Cr",rows=[{"label":"Honasa","value":2392},{"label":"Minimalist","value":690},{"label":"Pilgrim","value":408},{"label":"Plum","value":402},{"label":"Foxtale","value":383},{"label":"Deconstruct","value":165}],source="As in benchmark table; mixed FY25/FY26"),
  {"type":"kpis","items":[
   {"label":"Mamaearth app rating","cls":"V","value":"4.49★","note":"138K ratings","source":"AppGoblin (4 Dec 2026)"},
   {"label":"App installs","cls":"V","value":"23.8M","source":"AppGoblin (4 Dec 2026)"},
   {"label":"ASCI-flagged Honasa ads (2023)","cls":"V","value":"187","note":"94% influencer content","tone":"bad","source":"ASCI annual complaints report 2023"},
   {"label":"Ad spend FY26","cls":"V","value":"₹788 Cr","note":"32.9% of revenue","source":SRC_FIN}]},
  V(type="text",title="Competitive read",cls="H",items=[{"head":"Where Mamaearth wins:","body":"reach (3.2 lakh outlets, QC), price and awareness."},{"head":"Where it loses:","body":"proof of efficacy and personal guidance; evidence-led rivals grow faster (Minimalist +36%, Foxtale +92%)."},{"head":"Gaps in this pass:","body":"social follower counts, review mining and shelf prices not yet captured."}],source=SRC_WB)]}
customer={"id":"customer","label":"Customer Intelligence","status":"ready",
 "intro":"Desk research only: primary research (survey, interviews) has not been run. The strongest public signal is that Indian buyers want proof and personal guidance, and see most brands as interchangeable.",
 "blocks":[
  V(type="bars",title="What Indian skincare buyers say",cls="V",unit="% of respondents",rows=[{"label":"Prefer clinical evidence over storytelling","value":90},{"label":"Think brands look similar","value":75},{"label":"Would value a dermatologist recommendation","value":56},{"label":"Discover products on social media","value":54},{"label":"Trust influencers","value":2},{"label":"Have visited a dermatologist","value":2}],source="1Lattice/EVERQ survey via MediaNews4U (23 Nov 2026)",limits="Third-party survey; sample and method not fully published."),
  V(type="bars",title="Top Gen Z beauty concerns",cls="V",unit="% of respondents",rows=[{"label":"Pigmentation","value":63},{"label":"Hairfall","value":60},{"label":"Acne","value":55}],source="kindlife report via IndianTelevision (13 Jul 2026)"),
  V(type="text",title="Core problem (hypothesis)",cls="H",quote="I can't tell if this will work for my concern; every brand claims the same thing.",items=[{"head":"Moment:","body":"comparing 3 brands on one marketplace or QC screen."},{"head":"Non-AI fix first:","body":"proof on pack (test results, active %)."},{"head":"Possible AI role:","body":"cross-brand concern-to-routine guidance, to test in Phase 5."},{"head":"Validation needed:","body":"survey n≥400 and 12-15 interviews (kit in the Phase 4 page)."}],source=SRC_WB)]}
financial={"id":"financial","label":"Financial Intelligence","status":"ready",
 "intro":"Honasa's recovery since the Project Neev distribution reset in FY25: six quarters of rising revenue, ~70% gross margin, and a third of revenue still spent on advertising.",
 "blocks":[
  V(type="xy",title="Quarterly revenue and PAT",cls="V",labels=["Q1 FY26","Q2 FY26","Q3 FY26","Q4 FY26","Q1 FY27","Q2 FY27"],series=[{"name":"Revenue ₹ Cr","values":[595,538,602,657,756,731]},{"name":"PAT ₹ Cr","values":[41,39,50,69,90,73]}],unit="₹ Cr",source="Honasa quarterly results (Inc42, Indian Startup News, May-Nov 2026)"),
  V(type="bars",title="Where ₹100 of revenue goes (Q2 FY27)",cls="C",unit="₹",rows=[{"label":"Cost of goods","value":30.1},{"label":"Advertising","value":33.4},{"label":"Employees","value":10.0},{"label":"Other expenses","value":13.8},{"label":"EBITDA","value":12.7}],source="Honasa Q2 FY27 results; cost of goods = 100 − gross margin (calculated)"),
  V(type="table",span=2,title="Brand portfolio",cls="V",search=False,cols=[{"key":"label","label":"Brand"},{"key":"size","label":"Size signal"},{"key":"note","label":"Note"}],
   rows=[{"label":"Mamaearth","size":"~₹1,200-1,400 Cr TTM (est.)","note":"Calculated; high-teens growth; 3.2 lakh outlets"},
         {"label":"The Derma Co","size":"₹1,000 Cr+ ARR","note":"Evidence-led actives; 65k outlets"},
         {"label":"Reginald Men","size":"₹150 Cr ARR","note":"Acquired (BTM) for ₹195 Cr"},
         {"label":"Aqualogica, Dr Sheth's, BBlunt, Staze","size":"Not disclosed","note":"Younger brands growing >45% combined"}],
   source="Honasa Q2 FY27 concall (Nov 2026); Mamaearth estimate calculated",limits="ARR is an annualised run-rate, not reported revenue; Mamaearth figure is an estimate."),
  {"type":"kpis","items":[
   {"label":"TTM revenue","cls":"C","value":"₹2,746 Cr","note":"Q3 FY26-Q2 FY27","source":"Calculated from quarterly results"},
   {"label":"TTM PAT","cls":"C","value":"₹282 Cr","source":"Calculated from quarterly results"},
   {"label":"FY31 target","cls":"V","value":"₹5,550 Cr","note":"at 15% EBITDA","source":"Free Press Journal (4 Sep 2026)"},
   {"label":"IPO (Nov 2023)","cls":"V","value":"₹1,701 Cr","note":"₹308-324/share","source":"Deccan Herald (26 Oct 2023)"}]}]}
ai={"id":"ai","label":"AI Architecture","status":"partial",
 "intro":"Honasa uses AI heavily inside the company and not yet for shoppers. The architecture for any consumer-facing product comes in Phase 6, after Phase 5 selects the opportunity.",
 "blocks":[
  {"type":"planned","text":"Target architecture for a consumer product is Phase 6 work. Below is Honasa's publicly described internal AI stack."},
  V(type="cards",span=2,title="Honasa internal AI stack (public)",cls="V",cards=[
   {"head":"Agent OS","tag":"Operations","body":"30+ AI agents across planning, supply and marketing workflows.","cls":"V"},
   {"head":"Tesseract","tag":"Consumer data","body":"Data platform over 20M+ D2C customers and marketplace signals.","cls":"V"},
   {"head":"FormulaOS","tag":"R&D","body":"Formulation support for faster product development.","cls":"V"},
   {"head":"Creative OS","tag":"Marketing","body":"Generates and tests ad creative at scale.","cls":"V"}],source="Honasa FY26 annual report and Q2 FY27 concall"),
  V(type="text",title="Opportunity (hypothesis)",cls="H",items=[{"head":"Gap:","body":"none of these tools faces the shopper at the moment of choice."},{"head":"Candidate:","body":"concern-to-routine guidance across Honasa brands, with reasons tied to evidence."},{"head":"Guardrails:","body":"no medical claims; refer to a dermatologist for flagged conditions; ASCI-safe wording."}],source=SRC_WB)]}
def planned(i,l,t): return {"id":i,"label":l,"status":"planned","blocks":[{"type":"planned","text":t}]}
autopsy={"id":"autopsy","label":"Brand Autopsy","status":"ready",
 "intro":"Opinion section, argued from the evidence in the full 22-section Brand Autopsy in Notion.",
 "blocks":[
  V(type="text",span=2,title="Verdict and hot takes",cls="O",quote="6.7 / 10. The best-run D2C-to-FMCG transition in Indian beauty, wrapped around a flagship whose positioning is ageing.",
   items=[{"head":"Moat:","body":"moderate (3/5): distribution and portfolio, not the Mamaearth brand.","cls":"O"},
          {"head":"Hot take:","body":"Mamaearth didn't fix its positioning problem. Honasa launched a second brand to sell the answer, and that brand is now the growth engine.","cls":"O"},
          {"head":"Hot take:","body":"'Toxin-free' told you what's not in the bottle. Gen Z wants to know what is, and whether it works.","cls":"O"},
          {"head":"Hot take:","body":"Honasa still spends ₹33 of every ₹100 on ads. The profit came from kiranas and quick commerce, not from needing ads less.","cls":"O"},
          {"head":"Hot take:","body":"India's best-known D2C beauty brand now grows fastest in kiranas. D2C was the launch pad, not the business.","cls":"O"},
          {"head":"Hot take:","body":"Honasa built 30+ AI agents for itself and none for the shopper standing at the shelf wondering if the face wash will work.","cls":"O"},
          {"head":"UAmore relevance:","body":"★★★★★: same market, channels and price band. Build one hero SKU, use QC for replenishment, lead with what the product does.","cls":"O"}],
   source="Mamaearth Brand Autopsy (Notion, Dec 2026)"),
  V(type="table",title="Analyst scorecard",cls="O",search=False,cols=[{"key":"label","label":"Dimension"},{"key":"s","label":"Score /10"}],rows=[{"label":"Brand clarity","s":6},{"label":"Product innovation","s":6},{"label":"Marketing effectiveness","s":6},{"label":"Business model strength","s":8},{"label":"Moat","s":6},{"label":"Scalability","s":8},{"label":"Execution quality","s":7},{"label":"Overall","s":6.7}],source="Mamaearth Brand Autopsy (Notion, Dec 2026)")]}
# fix def_ key
for t in [overview]:
  for b in t["blocks"]:
    if "def_" in b: b["def"]=b.pop("def_")
data={"name":"Mamaearth","focus":"D2C beauty and personal care (Honasa Consumer)","accent":"#00A0DC","liveSlug":"mamaearth","theme":theme,"asOf":U,
 "entities":["Honasa (Mamaearth)","The Derma Co","Minimalist (HUL)","Foxtale","Plum","Pilgrim","Nykaa"],
 "disclosure":"Independent case study by Priya Garg. Not affiliated with, endorsed by or based on confidential information from Mamaearth or Honasa Consumer Ltd. Figures marked Verified come from public sources named under each chart. Honasa does not disclose Mamaearth-only revenue; group figures are labelled. No AI backend is connected to this dashboard; nothing here is AI-generated at runtime.",
 "tabs":[overview,market,competitor,customer,financial,ai,
   planned("strategy","Product Strategy","Phase 5 (opportunity scoring and product selection) is next, after primary research. Working hypothesis: proof on pack first, then cross-brand concern guidance."),
   planned("roadmap","Roadmap","Quarterly roadmap and PRD come after Phase 5 selects the product."),
   planned("analytics","Analytics","Retention, conversion and adoption models come in later phases; Honasa publishes no cohort data."),
   planned("recs","Recommendations","Ranked recommendations with evidence come after Phases 5-8."),
   autopsy]}
LEAD="Mamaearth Proof & Match"
PROB="“I can't tell if this will work for my concern; every brand claims the same thing”"
S=SRC_WB+": Honasa results and concalls (2026), Redseer (Mar 2026), 1Lattice/EVERQ (Nov 2026)"
def B(**k): return {**k,"source":S,"updated":U}
pm=[
 {"id":"pm-lifecycle","group":"Product management","label":"Product Lifecycle","status":"ready",
  "intro":f"End-to-end lifecycle for the working concept, {LEAD} (a hypothesis until Phase 5): conceive, plan, develop, test, launch, deliver, retire. Then where each Honasa brand sits on the product life cycle.",
  "blocks":[B(type="stages",span=2,title=f"Lifecycle plan: {LEAD}",sub="Click a stage for activities, owners, exit gate and metrics",cls="H",stages=[
   {"name":"Conceive","status":"now","what":f"Turn the core problem {PROB} into a concept: proof on pack and QC tiles (non-AI, ships first), then a neutral concern check that matches a routine across Mamaearth, The Derma Co and Aqualogica.","cls":"H","fields":[{"k":"Inputs","v":["Phases 1-4 desk research (done)","90% prefer clinical evidence","75% see brands as alike"]},{"k":"Exit gate","v":"Survey n≥400 confirms 'will it work for me' is a top-3 purchase barrier"}]},
   {"name":"Plan","status":"next","what":"Size the opportunity, check portfolio fit, write the PRD.","cls":"H","fields":[{"k":"Sizing","v":"20M+ D2C customers; Mamaearth est. ₹1,200-1,400 Cr TTM"},{"k":"Portfolio fit","v":"Routes concern-led buyers to the right Honasa brand instead of a rival"},{"k":"Exit gate","v":"Conversion lift outweighs cannibalisation between brands"}]},
   {"name":"Develop","status":"next","what":"Smallest version: proof labels on top 10 SKUs plus a 5-question concern check on the D2C site.","cls":"H","fields":[{"k":"MVP scope","v":["Test results on 10 hero SKUs","Concern quiz (rule-based first)","Routine of 3 products with one evidence-backed reason each"]},{"k":"Not in MVP","v":"Photo-based skin analysis"}]},
   {"name":"Test","status":"later","what":"A/B test on D2C site and one QC partner.","cls":"H","fields":[{"k":"Primary metric","v":"Add-to-cart rate on concern pages"},{"k":"Guardrails","v":["Return/complaint rate","No medical claims (ASCI)"]}]},
   {"name":"Launch","status":"later","what":"Roll out proof labels across channels; quiz on D2C, then marketplaces.","cls":"H","fields":[{"k":"Channels","v":["D2C site and app","QC tiles","Shelf talkers in modern trade"]}]},
   {"name":"Deliver","status":"later","what":"Keep evidence current, retrain the matcher, monitor claims.","cls":"H","fields":[{"k":"Owner","v":"Growth PM + regulatory"}]},
   {"name":"Retire","status":"later","what":"Sunset the quiz if conversion lift stays under 2% after two quarters; keep proof labels.","cls":"H","fields":[{"k":"Trigger","v":"No lift after 2 quarters"}]}]),
  B(type="plc",span=2,title="Honasa portfolio on the product life cycle",sub="Placement is analyst judgement from reported growth; hover a dot for the move",cls="C",items=[
   {"name":"Mamaearth","short":"Mamaearth","stage":"Maturity","note":"High-teens growth","move":"Proof story, prune SKUs","cls":"V"},
   {"name":"The Derma Co","short":"Derma Co","stage":"Growth","note":"₹1,000 Cr+ ARR","move":"Scale offline","cls":"V"},
   {"name":"Aqualogica","short":"Aqualogica","stage":"Growth","t":0.3,"note":"Younger brand, >45% group","move":"Focus on sunscreen","cls":"H"},
   {"name":"Dr Sheth's","short":"Dr Sheth's","stage":"Introduction","note":"Small, derm-led","move":"Niche clinical","cls":"H"},
   {"name":"Reginald Men","short":"Reginald","stage":"Growth","t":0.2,"note":"₹150 Cr ARR, acquired","move":"Men's grooming","cls":"V"},
   {"name":"BBlunt","short":"BBlunt","stage":"Maturity","t":0.7,"note":"Salon-led hair","move":"Review fit","cls":"H"},
   {"name":"Momspresso","short":"Momspresso","stage":"Decline","note":"Written down FY23","move":"Exited","cls":"V"}])]},
 {"id":"pm-upstream","group":"Product management","label":"Portfolio & Upstream Strategy","status":"ready",
  "intro":"Upstream product management: vision, portfolio fit, new concepts aimed at profit and the call on what to build first.",
  "blocks":[B(type="text",title="Vision and value alignment",cls="V",quote="Goodness Inside.",items=[{"head":"Safety first:","body":"toxin-free, MadeSafe-style positioning since 2016.","cls":"V"},{"head":"Profit:","body":"FY26 PAT ₹200 Cr; FY31 target ₹5,550 Cr at 15% EBITDA.","cls":"V"},{"head":"Test for every concept:","body":"does it prove the product works for this buyer's concern?","cls":"H"}]),
   B(type="table",title="Portfolio map and fit",cls="C",search=False,cols=[{"key":"label","label":"Brand"},{"key":"role","label":"Role"},{"key":"signal","label":"Signal"},{"key":"fit","label":"Fit"}],rows=[{"label":"Mamaearth","role":"Cash cow","signal":"High-teens growth","fit":"High"},{"label":"The Derma Co","role":"Star","signal":"₹1,000 Cr+ ARR","fit":"High"},{"label":"Aqualogica","role":"Question mark","signal":"Growing","fit":"Medium"},{"label":"Reginald Men","role":"Acquired growth","signal":"₹150 Cr ARR","fit":"Medium"},{"label":"BBlunt / Staze","role":"Question mark","signal":"Small","fit":"Low"}]),
   B(type="cards",span=2,title="New product concepts to grow profit",sub="Each concept states the profit lever, the evidence and the risk",cls="H",cards=[
    {"head":"Proof on pack","tag":"Non-AI · ships first","body":"Before/after test results and active % on the top 10 SKUs and QC tiles.","bullets":["Lever: conversion at comparison","Evidence: 90% want clinical proof","Risk: weak results become visible"],"cls":"H"},
    {"head":"Concern match","tag":"Lead AI concept","body":"Neutral concern check that recommends a routine across Honasa brands.","bullets":["Lever: higher basket, lower churn","Risk: cannibalisation, claim compliance"],"cls":"H"},
    {"head":"QC replenishment packs","tag":"Repeat","body":"Refill sizes and subscribe-and-save on quick commerce.","bullets":["Lever: repeat rate","Risk: QC margins"],"cls":"H"},
    {"head":"Tier-2/3 derm-lite","tag":"Reach","body":"Teledermatology partner referrals for flagged concerns.","bullets":["Lever: trust in non-metros (58% access gap)","Risk: cost"],"cls":"H"}])]},
 {"id":"pm-downstream","group":"Product management","label":"Downstream: GTM, Sales & Ops","status":"ready",
  "intro":"After development: marketing, channels, delivery and post-launch operations.",
  "blocks":[B(type="cards",span=2,title="Go-to-market by channel",cls="H",cards=[
    {"head":"Marketplaces (Amazon, Flipkart, Nykaa)","tag":"Largest online share","body":"Proof badges on listings; A+ content with test results.","cls":"H"},
    {"head":"Quick commerce","tag":"~10% of revenue","body":"Proof line on the tile; replenishment packs.","cls":"V"},
    {"head":"General trade (kiranas)","tag":"3.2 lakh outlets","body":"Shelf talkers with one proof point; sachets for trial.","cls":"V"},
    {"head":"D2C site and app","tag":"20M+ customers","body":"Home of the concern check; owned data.","cls":"V"}]),
   B(type="cards",span=2,title="Launch operations",cls="H",cards=[{"head":"Claims review","body":"Every proof line cleared against ASCI guidelines before print.","cls":"H"},{"head":"Creator briefs","body":"Mandatory disclosure; creators show test results, not just texture.","cls":"H"},{"head":"Distributor enablement","body":"Sales reps trained on 3 proof points per hero SKU.","cls":"H"}]),
   B(type="table",title="Launch KPIs",cls="H",search=False,cols=[{"key":"label","label":"KPI"},{"key":"target","label":"Target (hypothesis)"}],rows=[{"label":"Add-to-cart on hero SKUs","target":"+5% vs control"},{"label":"Ad spend % of revenue","target":"Below 32%"},{"label":"ASCI complaints","target":"Zero upheld"}])]},
 {"id":"pm-systems","group":"Product management","label":"Internal & External Products","status":"ready",
  "intro":"Product management covers tools used inside Honasa (HRIS, CRM, ERP, AI agents) as well as the products sold to customers.",
  "blocks":[B(type="cards",span=2,title="Internal products",cls="C",cards=[
    {"head":"ERP + distributor management","tag":"Project Neev","body":"Direct billing to ~1.2 lakh outlets after removing super-stockists.","cls":"V"},
    {"head":"CRM / consumer data (Tesseract)","tag":"20M+ customers","body":"Single view of D2C and marketplace signals.","cls":"V"},
    {"head":"HRIS","tag":"3,400+ employees","body":"Over half women; leadership churn in 2025 makes hiring tools matter.","cls":"V"},
    {"head":"Agent OS","tag":"30+ agents","body":"Internal automation across planning, supply and marketing.","cls":"V"}]),
   B(type="cards",span=2,title="External products",cls="C",cards=[{"head":"Physical goods","body":"Face, hair, body, baby, colour and sun care; hero Rice Face Wash ₹100 Cr+.","cls":"V"},{"head":"Digital","body":"D2C site and app (4.49★, 23.8M installs).","cls":"V"},{"head":"Planned digital","body":f"{LEAD} concern check (hypothesis).","cls":"H"}])]},
 {"id":"pm-voc","group":"Product management","label":"Voice of Customer & Research","status":"ready",
  "intro":"Desk-research findings on what customers need and where the gap is. Primary research is not yet run.",
  "blocks":[B(type="text",title="What we heard (public sources)",cls="V",quote=PROB.strip("“”"),items=[{"head":"Evidence:","body":"90% prefer clinical evidence; 75% see brands as alike.","cls":"V"},{"head":"Guidance:","body":"56% would value a derm recommendation; 2% have seen one.","cls":"V"},{"head":"Trust:","body":"54% discover on social, 2% trust influencers.","cls":"V"}]),
   B(type="table",title="Needs vs current offer",cls="H",search=False,cols=[{"key":"label","label":"Need"},{"key":"now","label":"Mamaearth today"},{"key":"gap","label":"Gap"}],rows=[{"label":"Will it work for my concern?","now":"Ingredient story","gap":"High"},{"label":"Safe for my skin","now":"Toxin-free claim","gap":"Low"},{"label":"Affordable","now":"Mass-premium prices","gap":"Low"},{"label":"Easy to buy","now":"3.2 lakh outlets + QC","gap":"Low"}]),
   B(type="cards",span=2,title="Research plan",cls="H",cards=[{"head":"Survey","body":"n≥400 buyers of face wash/serum; barriers and trust signals.","cls":"H"},{"head":"Interviews","body":"12-15 across metro, Tier-2, parents and Gen Z.","cls":"H"},{"head":"Review mining","body":"Top 10 SKUs on Amazon/Nykaa: 'didn't work' themes.","cls":"H"}])]},
 {"id":"pm-brief","group":"Product management","label":"Roadmap Brief & Risk","status":"ready",
  "intro":f"One-page brief for {LEAD}: what, why, for whom, how and when. Provisional until Phase 5.",
  "blocks":[B(type="cards",span=2,title="Product brief",cls="H",cards=[{"head":"What","body":"Proof on pack + a neutral concern-to-routine check across Honasa brands.","cls":"H"},{"head":"Why","body":"Buyers can't tell which product works; proof wins share (Minimalist, Derma Co).","cls":"H"},{"head":"For whom","body":"Concern-led women 18-35, metro and Tier-2.","cls":"H"},{"head":"When","body":"Proof labels in 1 quarter; quiz pilot in 2 quarters.","cls":"H"}]),
   B(type="table",title="Roadmap (Now / Next / Later)",cls="H",search=False,cols=[{"key":"label","label":"Horizon"},{"key":"what","label":"What"}],rows=[{"label":"Now","what":"Run survey and interviews; test results for 10 SKUs"},{"label":"Next","what":"Proof labels live; rule-based concern quiz on D2C"},{"label":"Later","what":"AI matcher across brands; QC and marketplace rollout"}]),
   B(type="cards",span=2,title="Risks",cls="H",cards=[{"head":"Weak results exposed","body":"Mitigate: start with SKUs that have strong data.","cls":"H"},{"head":"Medical claim risk","body":"Mitigate: regulatory review; refer flagged concerns.","cls":"H"},{"head":"Cannibalisation","body":"Mitigate: measure group basket, not brand.","cls":"H"},{"head":"Data privacy","body":"Mitigate: DPDP-compliant consent for skin data.","cls":"H"}])]},
 {"id":"pm-personas","group":"Product management","label":"Customer Personas","status":"ready",
  "intro":"Proto-personas from desk research; to be validated with interviews.",
  "blocks":[B(type="personas",span=2,title="Mamaearth personas",cls="H",personas=[
   {"name":"Ananya Iyer","segment":"Gen Z concern-led buyer","age":"22","location":"Pune","occupation":"Final-year student","income":"₹6k/month allowance","quote":"Every brand says it fixes pigmentation. Show me proof.","personality":["Researcher","Skeptical","Social"],"goals":["Clear pigmentation","Spend under ₹500"],"dreams":"Confident without filters","skill":4,"skillLabel":"Power user","frustrations":["Same claims everywhere","Influencer ads"],"channels":["Instagram reels","Nykaa","Blinkit"],"features":["Test results","Active %"],"satisfaction":["Visible change in 4 weeks"],"build":["Proof on pack","Concern match"],"cls":"H","basis":"Desk research proto-persona"},
   {"name":"Rohit & Meera Sharma","segment":"New parents","age":"31","location":"Jaipur","occupation":"Bank officer / teacher","income":"₹14 LPA household","quote":"For the baby, safe comes first. Then price.","personality":["Cautious","Loyal","Value-focused"],"goals":["Safe baby care","Easy reorders"],"dreams":"A healthy, happy child","skill":2,"skillLabel":"Moderate","frustrations":["Fake products online"],"channels":["Amazon","Local chemist"],"features":["Safety certification","Refill packs"],"satisfaction":["No rashes, reliable stock"],"build":["QC replenishment packs"],"cls":"H","basis":"Desk research proto-persona"},
   {"name":"Kavita Reddy","segment":"Tier-2 working woman","age":"34","location":"Vijayawada","occupation":"Pharmacy owner","income":"₹9 LPA","quote":"No dermatologist nearby. I buy what the shop recommends.","personality":["Practical","Busy","Trusting of experts"],"goals":["Hairfall control"],"dreams":"Grow her business","skill":2,"skillLabel":"Moderate","frustrations":["No expert advice"],"channels":["Kirana","WhatsApp"],"features":["Simple guidance","Sachets"],"satisfaction":["Less hairfall in 2 months"],"build":["Tier-2 derm-lite referrals"],"cls":"H","basis":"Desk research proto-persona"}])]}]
hdr="// Mamaearth base dashboard data (generated). V verified, C calculated, S simulated, H hypothesis, O opinion.\n// Independent case study by Priya Garg. Not affiliated with Mamaearth or Honasa Consumer Ltd.\n"
os.makedirs("/home/user/brand-dashboard-data/framer-src",exist_ok=True)
open("/home/user/brand-dashboard-data/framer-src/MamaearthData.tsx","w").write(hdr+"export const MAMAEARTH: any = "+json.dumps(data,ensure_ascii=False,indent=1)+"\n")
open("/home/user/brand-dashboard-data/framer-src/MamaearthPM.tsx","w").write("// Product-management lifecycle tabs for Mamaearth (generated). Proto-personas and concepts are hypotheses until primary research is run.\nexport const MAMAEARTH_PM: any[] = "+json.dumps(pm,ensure_ascii=False,indent=1)+"\n")
print("ok")
