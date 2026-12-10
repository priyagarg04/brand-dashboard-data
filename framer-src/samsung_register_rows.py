# Samsung data register spec. cls: V verified, C calculated, S simulated, H hypothesis
S = {
 'q3': ("Samsung Q3 2026 earnings release (29 Oct 2026)","https://news.samsung.com/global/samsung-electronics-announces-third-quarter-2026-results","2026-10-29"),
 'fy25': ("Samsung Q4/FY2025 earnings release (28 Jan 2026)","https://news.samsung.com/global/samsung-electronics-announces-fourth-quarter-and-fy-2025-results","2026-01-28"),
 'sie': ("Samsung India FY26 RoC filing via Tofler, indiantelevision.com (23 Sep 2026)","https://indiantelevision.com/mam/samsung-india-profit-falls-36-per-cent-to-rs-7228-crore-in-fy26/","2026-09-23"),
 'cpin': ("Counterpoint India smartphone Q3 2026 (22 Oct 2026)","https://www.counterpointresearch.com/en/insights/india-smartphone-market-slumps-20-yoy-in-q3-sub-inr-20000-shipments-nearly-halve","2026-10-22"),
 'omin': ("Omdia India Q3 2026 via FoneArena (21 Oct 2026)","https://www.fonearena.com/blog/495330/india-smartphone-shipments-q3-2026.html","2026-10-21"),
 'omgl': ("Omdia global smartphone 3Q26 (15 Oct 2026)","https://omdia.tech.informa.com/pr/2026/oct/global-smartphone-market-shrinks-20percent-in-3q26-as-memory-crisis-reshapes-competition","2026-10-15"),
 'idc25': ("IDC Worldwide Quarterly Mobile Phone Tracker, FY2025 prelim (13 Jan 2026)","https://www.idc.com/resource-center/press-releases/q425mobilephonetop5/","2026-01-13"),
 'dram': ("Counterpoint DRAM tracker Q3 2026 (5 Nov 2026)","https://www.counterpointresearch.com/en/insights/dram-super-cycle-nears-dollar-200b","2026-11-05"),
 'apin': ("Apple India FY26 RoC filing via Inc42 (20 Oct 2026)","https://inc42.com/buzz/apple-indias-fy26-profit-jumps-66-yoy-to-%E2%82%B95311-cr-revenue-up-31/","2026-10-20"),
 'tv': ("Open Magazine citing Omdia (8 Sep 2026)","https://openthemagazine.com/business/samsungs-tv-crown-under-siege-how-tcl-miniled-rivals-and-indias-price-wars-are-squeezing-profits","2026-09-08"),
 'gai': ("Reuters via Business Standard (5 Jan 2026)","https://www.business-standard.com/technology/tech-news/samsung-plans-to-double-devices-powered-by-google-gemini-to-800-mn-in-2026-126010500487_1.html","2026-01-05"),
 'ib': ("Interbrand Best Global Brands 2026 via Samsung Newsroom (28 Oct 2026)","https://news.samsung.com/global/samsung-ranks-no-5-in-interbrands-best-global-brands-2026-for-seventh-consecutive-year","2026-10-28"),
 'hike': ("Deccan Herald (16 Nov 2026)","https://www.deccanherald.com/business/samsung-xiaomi-raise-smartphone-prices-again-in-india-4219782","2026-11-16"),
 'svc': ("Samsung India 30 years of service, via TelecomLead (25 May 2026)","https://telecomlead.com/smart-phone/samsung-marks-30-years-of-customer-service-in-india-with-ai-powered-support-and-3000-service-touchpoints-125999","2026-05-25"),
 'cpsv': ("Counterpoint India after-sales survey, commissioned by Xiaomi (15 Sep 2025)","https://counterpointresearch.com/jp/insights/survey-4-in-10-india-smartphone-consumers-require-repeat-visits%20for-repairs","2025-09-15"),
 '91sp': ("91mobiles Great Indian Smartphone Survey 2026 (n>10,000)","https://www.91mobiles.com/hub/the-great-indian-smartphone-survey-2026-summary/","2026-09-30"),
 '91tv': ("91mobiles Great Indian Smart TV Survey 2026 (n>5,000)","https://www.91mobiles.com/hub/the-great-indian-smart-tv-survey-2026-summary/","2026-06-30"),
 'cmr': ("CMR Smartphone AI Pulse 2026 (n>2,000, 13 Jul 2026)","https://cmrindia.com/68-prioritize-ai-features-82-cite-trust-as-key-smartphone-purchase-driver-cmr-study/","2026-07-13"),
 'msp': ("MySmartPrice Consumer Insights 2026 (n>11,000, fielded Q1 2026)","https://www.mysmartprice.com/gear/others/others-features/msp-consumer-insights-2026-why-indians-are-keeping-smartphones-longer-and-spending-more/","2026-04-15"),
 'cp25': ("Counterpoint India 2025 via FoneArena (2 Feb 2026)","https://www.fonearena.com/blog/474743/india-smartphone-market-2025-counterpoint.html","2026-02-02"),
 'comm': ("Samsung Members India community threads (2023-2026)","https://r2.community.samsung.com/t5/Tech-Talk/S22-Ultra-Line-Issue/m-p/22493107","2026-11-30"),
 'calc': ("Calculated by Priya Garg from rows cited in Notes","",None),
 'hyp': ("Analyst judgement (Priya Garg), to test in primary research","",None),
}
R = []
def r(metric, entity, value, unit, disp, period, dataset, cls, phase, tab, module, src, notes="", co=False):
    R.append(dict(metric=metric, entity=entity, value=value, unit=unit, disp=disp, period=period, dataset=dataset, cls=cls, phase=phase, tab=tab, module=module, src=src, notes=notes, co=co))
# Phase 1 company
r("Consolidated revenue","Samsung Electronics",333.6,"KRW T","₩333.6T","FY2025","Revenue history","V",1,"Executive Overview","Company",'fy25')
r("Operating profit","Samsung Electronics",43.6,"KRW T","₩43.6T","FY2025","Profitability","V",1,"Executive Overview","Company",'fy25')
r("R&D spend","Samsung Electronics",37.7,"KRW T","₩37.7T (record)","FY2025","Profitability","V",1,"Financial Intelligence","Company",'fy25')
r("Operating margin","Samsung Electronics",13.1,"%","13.1%","FY2025","Profitability","C",1,"Financial Intelligence","Company",'calc',"43.6 ÷ 333.6")
r("R&D intensity","Samsung Electronics",11.3,"%","11.3% of revenue","FY2025","Profitability","C",1,"Financial Intelligence","Company",'calc',"37.7 ÷ 333.6")
r("Quarterly revenue","Samsung Electronics",93.8,"KRW T","₩93.8T","Q4 2025","Revenue history","V",1,"Financial Intelligence","Company",'fy25')
r("Quarterly operating profit","Samsung Electronics",20.1,"KRW T","₩20.1T","Q4 2025","Profitability","V",1,"Financial Intelligence","Company",'fy25')
r("Quarterly revenue","Samsung Electronics",195.3,"KRW T","₩195.3T (record, +14% QoQ)","Q3 2026","Revenue history","V",1,"Executive Overview","Company",'q3')
r("Quarterly operating profit","Samsung Electronics",107.4,"KRW T","₩107.4T","Q3 2026","Profitability","V",1,"Executive Overview","Company",'q3')
r("Operating margin","Samsung Electronics",55.0,"%","55.0%","Q3 2026","Profitability","C",1,"Financial Intelligence","Company",'calc',"107.4 ÷ 195.3")
r("Q3 2026 operating profit vs all of FY2025","Samsung Electronics",2.46,"Ratio","2.5x","Q3 2026 vs FY2025","Profitability","C",1,"Executive Overview","Company",'calc',"107.4 ÷ 43.6")
r("DS (chips) revenue","Samsung DS",147.1,"KRW T","₩147.1T","Q3 2026","Segment KPIs","V",1,"Financial Intelligence","Company",'q3')
r("DS (chips) operating profit","Samsung DS",106.5,"KRW T","₩106.5T","Q3 2026","Segment KPIs","V",1,"Financial Intelligence","Company",'q3')
r("DS share of group operating profit","Samsung DS",99.2,"%","99.2%","Q3 2026","Segment KPIs","C",1,"Executive Overview","Company",'calc',"106.5 ÷ 107.4")
r("DS share of group revenue","Samsung DS",75.3,"%","75.3%","Q3 2026","Segment KPIs","C",1,"Financial Intelligence","Company",'calc',"147.1 ÷ 195.3")
r("MX + Networks revenue","Samsung MX/NW",37.7,"KRW T","₩37.7T","Q3 2026","Segment KPIs","V",1,"Financial Intelligence","Company",'q3')
r("MX + Networks operating profit","Samsung MX/NW",-0.6,"KRW T","−₩0.6T (loss)","Q3 2026","Segment KPIs","V",1,"Financial Intelligence","Company",'q3',"Memory cost inflation; earnings down YoY")
r("VD + DA revenue","Samsung VD/DA",13.9,"KRW T","₩13.9T","Q3 2026","Segment KPIs","V",1,"Financial Intelligence","Company",'q3')
r("VD + DA operating profit","Samsung VD/DA",-0.2,"KRW T","−₩0.2T (loss)","Q3 2026","Segment KPIs","V",1,"Financial Intelligence","Company",'q3')
r("DX division operating profit","Samsung DX",-0.8,"KRW T","−₩0.8T (loss)","Q3 2026","Segment KPIs","V",1,"Executive Overview","Company",'q3',"All consumer devices combined")
r("SDC (display) revenue","Samsung Display",8.0,"KRW T","₩8.0T","Q3 2026","Segment KPIs","V",1,"Financial Intelligence","Company",'q3')
r("SDC (display) operating profit","Samsung Display",1.1,"KRW T","₩1.1T","Q3 2026","Segment KPIs","V",1,"Financial Intelligence","Company",'q3')
r("MX + Networks revenue","Samsung MX/NW",29.3,"KRW T","₩29.3T","Q4 2025","Segment KPIs","V",1,"Financial Intelligence","Company",'fy25')
r("MX + Networks operating profit","Samsung MX/NW",1.9,"KRW T","₩1.9T","Q4 2025","Segment KPIs","V",1,"Financial Intelligence","Company",'fy25')
r("DS (chips) operating profit","Samsung DS",16.4,"KRW T","₩16.4T","Q4 2025","Segment KPIs","V",1,"Financial Intelligence","Company",'fy25')
r("Capex guidance","Samsung Electronics",84.4,"KRW T","~₩84.4T","FY2026","Profitability","V",1,"Financial Intelligence","Company",'q3',"Q3 capex ₩29T, of which DS ₩27.2T")
r("Planned shareholder returns","Samsung Electronics",100,"KRW T","₩90-110T (est.)","FY2026","Profitability","V",1,"Financial Intelligence","Company",'q3',"Midpoint used as value",True)
r("Brand value","Samsung",105.2,"USD B","$105.2B (#5)","2026","Company profile","V",1,"Executive Overview","Company",'ib',"7th consecutive year at #5")
r("Galaxy AI devices in use","Samsung",400,"Count M","~400M","2025","Product portfolio","V",1,"Executive Overview","Company",'gai',"Target 800M in 2026",True)
r("Galaxy AI brand awareness","Samsung",80,"%","~80% (from ~30%)","2025","Product portfolio","V",1,"Customer Intelligence","Customer",'gai',"Samsung's own survey",True)
# India entity
r("Samsung India revenue from operations","Samsung India Electronics",111183,"INR Cr","₹1,11,183 Cr (+1.2%)","FY26","Revenue history","V",1,"Executive Overview","Company",'sie')
r("Samsung India net profit","Samsung India Electronics",7228,"INR Cr","₹7,228 Cr (−36%)","FY26","Profitability","V",1,"Executive Overview","Company",'sie',"FY25: ₹11,287.5 Cr")
r("Samsung India net margin","Samsung India Electronics",6.5,"%","6.5% (FY25: 10.3%)","FY26","Profitability","C",1,"Financial Intelligence","Company",'calc',"7,228 ÷ 1,11,183; FY25 11,287.5 ÷ 1,09,865")
r("Mobile phone revenue","Samsung India Electronics",81472,"INR Cr","₹81,472 Cr (−1.4%)","FY26","Segment KPIs","V",1,"Financial Intelligence","Company",'sie')
r("Mobile share of India revenue","Samsung India Electronics",73.3,"%","73.3%","FY26","Segment KPIs","C",1,"Financial Intelligence","Company",'calc',"81,472 ÷ 1,11,183")
r("Home appliances revenue","Samsung India Electronics",12241,"INR Cr","₹12,241 Cr (+3.5%)","FY26","Segment KPIs","V",1,"Financial Intelligence","Company",'sie')
r("TV & audio revenue","Samsung India Electronics",8056,"INR Cr","₹8,056 Cr (+8.5%)","FY26","Segment KPIs","V",1,"Financial Intelligence","Company",'sie')
r("Domestic (India) revenue","Samsung India Electronics",65873,"INR Cr","₹65,873 Cr (+9.3%)","FY26","Segment KPIs","V",1,"Financial Intelligence","Company",'sie')
r("Export revenue","Samsung India Electronics",41069,"INR Cr","₹41,069 Cr (−5.6%)","FY26","Segment KPIs","V",1,"Financial Intelligence","Company",'sie')
r("Advertising & promotion spend","Samsung India Electronics",3851,"INR Cr","₹3,851 Cr (−11.9%)","FY26","Profitability","V",1,"Financial Intelligence","Company",'sie')
r("Royalty paid to Korean parent","Samsung India Electronics",3474,"INR Cr","₹3,474 Cr (+7.2%)","FY26","Profitability","V",1,"Financial Intelligence","Company",'sie')
r("Royalty vs net profit","Samsung India Electronics",48.1,"%","48% of profit","FY26","Profitability","C",1,"Financial Intelligence","Company",'calc',"3,474 ÷ 7,228")
r("Service touchpoints in India","Samsung India Electronics",3000,"Count","3,000+ (12,500 engineers)","May 2026","Company profile","V",1,"Customer Intelligence","Company",'svc',"",True)
# Phase 2 market
r("Global smartphone shipments","Market",1260.3,"Count M","1,260M (+1.9%)","2025","Market size","V",2,"Market Intelligence","Market",'idc25')
r("Samsung global smartphone shipments","Samsung",241.2,"Count M","241.2M (19.1%)","2025","Market share","V",2,"Market Intelligence","Market",'idc25')
r("Apple global smartphone shipments","Apple",247.8,"Count M","247.8M (19.7%)","2025","Market share","V",2,"Market Intelligence","Market",'idc25')
r("Xiaomi global smartphone shipments","Xiaomi",165.3,"Count M","165.3M (13.1%)","2025","Market share","V",2,"Market Intelligence","Market",'idc25')
r("Global smartphone shipments change","Market",-20,"%","−20% YoY (lowest Q3 since 2013)","Q3 2026","Market trends","V",2,"Market Intelligence","Market",'omgl')
r("Samsung global smartphone share","Samsung",23,"%","23% (#1)","Q3 2026","Market share","V",2,"Market Intelligence","Market",'omgl')
r("Apple global smartphone share","Apple",22,"%","22%","Q3 2026","Market share","V",2,"Market Intelligence","Market",'omgl')
r("Xiaomi global smartphone share","Xiaomi",12,"%","12%","Q3 2026","Market share","V",2,"Market Intelligence","Market",'omgl')
r("OPPO group global smartphone share","OPPO",9,"%","9%","Q3 2026","Market share","V",2,"Market Intelligence","Market",'omgl')
r("vivo global smartphone share","vivo",8,"%","8%","Q3 2026","Market share","V",2,"Market Intelligence","Market",'omgl')
r("India smartphone market value growth","Market",8,"%","+8% value, +1% volume","2025","Market trends","V",2,"Market Intelligence","Market",'cp25')
r("India premium (>₹30k) share of shipments","Market",22,"%","22% (record)","2025","Market trends","V",2,"Market Intelligence","Market",'cp25')
r("India smartphone shipments","Market",35.8,"Count M","35.8M (−26% YoY)","Q3 2026","Market size","V",2,"Market Intelligence","Market",'omin')
r("India sub-₹20k shipments change","Market",-47,"%","−47% YoY","Q3 2026","Market trends","V",2,"Market Intelligence","Market",'cpin')
r("Global DRAM revenue","Market",200,"USD B","~$200B (+369% YoY)","Q3 2026","Market size","V",2,"Market Intelligence","Market",'dram')
r("Samsung DRAM revenue share","Samsung",38,"%","38% (#1)","Q3 2026","Market share","V",2,"Market Intelligence","Market",'dram')
r("CXMT DRAM revenue share","CXMT",9,"%","9%","Q3 2026","Market share","V",2,"Market Intelligence","Market",'dram')
r("Component (memory) cost increase since mid-2025","Market",300,"%","~+300%","Nov 2026","Market trends","V",2,"Market Intelligence","Market",'hike',"As reported; shortage expected to last to 2027+")
r("Samsung global TV value share","Samsung",29.1,"%","29.1% (by value)","2025","Market share","V",2,"Market Intelligence","Market",'tv',"Omdia; >$2,500 share 54.3%")
r("Samsung vs TCL global LCD-TV shipment share","Samsung",13.7,"%","Samsung 13.7% vs TCL 13.8%","Jun 2026","Market share","V",2,"Market Intelligence","Market",'tv',"TCL overtook Samsung on LCD-TV units")
r("India serviceable market: Samsung India domestic revenue pool","Market",65873,"INR Cr","SAM anchor ₹65,873 Cr","FY26","Market size","C",2,"Market Intelligence","Market",'calc',"Samsung domestic revenue used as observed floor; TAM/SAM in INR not published consistently")
# Phase 3 competitors
r("India smartphone share (Counterpoint)","Samsung",17,"%","17% (#1 after 9 quarters)","Q3 2026","Market share","V",3,"Competitor Intelligence","Competitors",'cpin')
r("India smartphone share (Counterpoint)","vivo",16,"%","16%","Q3 2026","Market share","V",3,"Competitor Intelligence","Competitors",'cpin')
r("India smartphone share (Counterpoint)","OPPO",12,"%","12%","Q3 2026","Market share","V",3,"Competitor Intelligence","Competitors",'cpin')
r("India smartphone share (Counterpoint)","Xiaomi",12,"%","12%","Q3 2026","Market share","V",3,"Competitor Intelligence","Competitors",'cpin')
r("India smartphone shipments (Omdia)","Samsung",6.7,"Count M","6.7M","Q3 2026","Market share","V",3,"Competitor Intelligence","Competitors",'omin')
r("India smartphone shipments (Omdia)","vivo",6.4,"Count M","6.4M (−34%)","Q3 2026","Market share","V",3,"Competitor Intelligence","Competitors",'omin')
r("India smartphone shipments (Omdia)","OPPO",4.9,"Count M","4.9M (−24%)","Q3 2026","Market share","V",3,"Competitor Intelligence","Competitors",'omin')
r("India smartphone shipments (Omdia)","Xiaomi",4.7,"Count M","4.7M (−28%)","Q3 2026","Market share","V",3,"Competitor Intelligence","Competitors",'omin')
r("India smartphone shipments (Omdia)","Apple",3.9,"Count M","3.9M","Q3 2026","Market share","V",3,"Competitor Intelligence","Competitors",'omin')
r("Apple India revenue","Apple India",104000,"INR Cr","₹1.04 lakh Cr (+31%)","FY26","Competitor P&L","V",3,"Competitor Intelligence","Competitors",'apin')
r("Apple India net profit","Apple India",5311,"INR Cr","₹5,311 Cr (+66%)","FY26","Competitor P&L","V",3,"Competitor Intelligence","Competitors",'apin')
r("Apple India revenue ÷ Samsung India domestic revenue","Apple India",1.58,"Ratio","1.58x","FY26","Competitor P&L","C",3,"Competitor Intelligence","Competitors",'calc',"1,04,000 ÷ 65,873. Entities differ (Apple India mostly domestic sales; Samsung domestic line covers phones, TVs, appliances). Directional only.")
r("Samsung India revenue growth vs Apple India","Samsung India Electronics",1.2,"%","+1.2% vs Apple +31%","FY26","Competitor P&L","C",3,"Competitor Intelligence","Competitors",'calc',"From the two RoC filings")
r("Samsung price hike (Galaxy A/F avg)","Samsung",5.36,"%","~5.4% avg","Nov 2026","Pricing & fees","V",3,"Competitor Intelligence","Competitors",'hike')
r("Xiaomi price hike (Redmi avg)","Xiaomi",10.02,"%","~10.0% avg","Nov 2026","Pricing & fees","V",3,"Competitor Intelligence","Competitors",'hike')
r("India smart TV ownership share (survey)","Samsung",17.9,"%","17.9% (LG 17.2%, Sony 15.7%)","2026","Market share","V",3,"Competitor Intelligence","Competitors",'91tv',"Survey ownership, not sales share")
# Phase 4 customer
r("India smartphone ownership (survey)","Samsung",20.1,"%","20.1% (#1)","2026","Voice of customer","V",4,"Customer Intelligence","Customer",'91sp')
r("Next-purchase intent (survey)","Samsung",20.5,"%","20.5% (Apple 15.7%)","2026","Voice of customer","V",4,"Customer Intelligence","Customer",'91sp')
r("Brand loyalty (would buy same brand)","Samsung",50.3,"%","50.3%","2026","Voice of customer","V",4,"Customer Intelligence","Customer",'91sp')
r("Brand loyalty (would buy same brand)","Apple",70.2,"%","70.2%","2026","Voice of customer","V",4,"Customer Intelligence","Customer",'91sp')
r("Brand loyalty (would buy same brand)","Google",71.5,"%","71.5%","2026","Voice of customer","V",4,"Customer Intelligence","Customer",'91sp')
r("Loyalty gap: Samsung vs Apple","Samsung",19.9,"%","−19.9 pts","2026","Voice of customer","C",4,"Customer Intelligence","Customer",'calc',"70.2 − 50.3")
r("AI satisfaction (survey)","Samsung",42.7,"%","42.7% (Google 63.8%)","2026","Voice of customer","V",4,"Customer Intelligence","Customer",'91sp')
r("Users on a phone older than 2 years","Market",50,"%",">50%","Q1 2026","Voice of customer","V",4,"Customer Intelligence","Customer",'msp',"Lengthening replacement cycle")
r("Would pay a premium for AI features","Market",42,"%",">42%","Q1 2026","Voice of customer","V",4,"Customer Intelligence","Customer",'msp')
r("Say AI matters in next phone (Gen Z)","Market",72,"%","72% (millennials 65%)","2026","Voice of customer","V",4,"Customer Intelligence","Customer",'cmr')
r("Say transparent data practice would raise AI trust","Market",82,"%","82%","2026","Voice of customer","V",4,"Customer Intelligence","Customer",'cmr')
r("Actively use AI imaging features","Market",77,"%","77%","2026","Voice of customer","V",4,"Customer Intelligence","Customer",'cmr')
r("Needed more than one service visit","Market",40,"%","~4 in 10","Aug-Sep 2025","Voice of customer","V",4,"Customer Intelligence","Customer",'cpsv',"Xiaomi-commissioned; Samsung among top 3 for first-visit fix")
r("Display = most common repair issue","Market",31,"%","31% of repairs","Aug-Sep 2025","Voice of customer","V",4,"Customer Intelligence","Customer",'cpsv')
r("Say repair costs high","Market",43,"%","43%","Aug-Sep 2025","Voice of customer","V",4,"Customer Intelligence","Customer",'cpsv')
r("Green-line display complaints (qualitative)","Samsung",0,"Text","Recurring threads S20-S23, Note, A/M series","2023-2026","Voice of customer","V",4,"Customer Intelligence","Customer",'comm',"Count not measurable from public data; volume is not a rate")
# Hypotheses / pain scores (H)
for name,score in [("Will this phone stay good for 3-4 years (updates, battery, display)?",4.5),("Price rose and I can't tell what extra I'm getting",4.2),("Repair is slow or costly when the screen fails",4.0),("Galaxy AI features: don't know which ones are worth using",3.4),("Ecosystem (watch, TV, fridge) setup and value unclear",2.9)]:
    r("Pain score: "+name,"Samsung customer (India)",score,"Score",f"{score}/5","Dec 2026","Pain point scores","H",4,"Customer Intelligence","Customer",'hyp',"Desk-evidence weighting, not a survey result")
r("Core problem statement","Samsung customer (India)",0,"Text","I'm paying more and keeping my phone longer, so I need to know it will stay good and get fixed fast if it doesn't.","Dec 2026","Segments","H",4,"Customer Intelligence","Customer",'hyp')
