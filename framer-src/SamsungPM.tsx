// Product-management lifecycle tabs for Samsung (generated). V verified, C calculated, S simulated, H hypothesis.
// Independent case study by Priya Garg. Not affiliated with Samsung. Concepts and proto-personas are hypotheses from desk research until Phase 5 and primary research are run.
export const SAMSUNG_PM: any[] = [
 {
  "id": "pm-lifecycle",
  "group": "Product management",
  "label": "Product Lifecycle",
  "status": "ready",
  "intro": "End-to-end lifecycle for the working concept, Galaxy Ownership Promise (a hypothesis until Phase 5 scoring): conceive, plan, develop, test, launch, deliver, retire. Then where each part of Samsung's portfolio sits on the product life cycle.",
  "blocks": [
   {
    "type": "stages",
    "span": 2,
    "title": "Lifecycle plan: Galaxy Ownership Promise",
    "sub": "Click a stage for activities, owners, exit gate and metrics",
    "cls": "H",
    "stages": [
     {
      "name": "Conceive",
      "status": "now",
      "what": "Turn the core problem into a concept. Problem: “I'm paying more and keeping my phone longer, so I need to know it will stay good and get fixed fast.” Concept: Galaxy Ownership Promise: a published promise per Galaxy model (years of OS and security updates, battery health floor, repair turnaround, guaranteed trade-in value), tracked in the Samsung Members app. The non-AI promise ships before any AI layer.",
      "cls": "H",
      "fields": [
       {
        "k": "Inputs",
        "v": [
         "Phases 1-4 desk research (done)",
         "Loyalty 50.3% vs Apple 70.2%",
         ">50% of phones older than 2 years"
        ]
       },
       {
        "k": "Owner",
        "v": [
         "Product lead, MX India"
        ]
       },
       {
        "k": "Exit gate",
        "v": [
         "Problem confirmed by >40% of surveyed owners"
        ]
       },
       {
        "k": "Metrics",
        "v": [
         "Problem incidence",
         "Willingness to switch"
        ]
       }
      ]
     },
     {
      "name": "Plan",
      "status": "next",
      "what": "Size the opportunity, write the PRD, agree service SLAs with Samsung Care+ and authorised service centres.",
      "cls": "H",
      "fields": [
       {
        "k": "Owner",
        "v": [
         "PM + service ops"
        ]
       },
       {
        "k": "Exit gate",
        "v": [
         "Phase 5 scoring ranks it top-2"
        ]
       },
       {
        "k": "Metrics",
        "v": [
         "RICE score",
         "Cost per promise"
        ]
       }
      ]
     },
     {
      "name": "Develop",
      "status": "later",
      "what": "Promise page per model, repair-tracker in Samsung Members, trade-in value lock, pickup-and-drop booking.",
      "cls": "H",
      "fields": [
       {
        "k": "Owner",
        "v": [
         "Members app squad"
        ]
       },
       {
        "k": "Exit gate",
        "v": [
         "Beta in 2 cities"
        ]
       },
       {
        "k": "Metrics",
        "v": [
         "Repair turnaround days"
        ]
       }
      ]
     },
     {
      "name": "Test",
      "status": "later",
      "what": "A/B test in India: promise shown at purchase vs control; measure conversion and 12-month rebuy intent.",
      "cls": "H",
      "fields": [
       {
        "k": "Owner",
        "v": [
         "Growth + research"
        ]
       },
       {
        "k": "Exit gate",
        "v": [
         "Significant lift in conversion or intent"
        ]
       },
       {
        "k": "Metrics",
        "v": [
         "Conversion",
         "NPS",
         "Rebuy intent"
        ]
       }
      ]
     },
     {
      "name": "Launch",
      "status": "later",
      "what": "Galaxy S and A series in India first, retail staff trained, promise on box and store shelf.",
      "cls": "H",
      "fields": [
       {
        "k": "Owner",
        "v": [
         "Marketing + retail"
        ]
       },
       {
        "k": "Exit gate",
        "v": [
         "Service SLA met for 90 days"
        ]
       },
       {
        "k": "Metrics",
        "v": [
         "Share in ₹30k+ band"
        ]
       }
      ]
     },
     {
      "name": "Deliver",
      "status": "later",
      "what": "Run service SLAs, publish a quarterly promise scorecard.",
      "cls": "H",
      "fields": [
       {
        "k": "Owner",
        "v": [
         "Service ops"
        ]
       },
       {
        "k": "Exit gate",
        "v": [
         "SLA ≥95%"
        ]
       },
       {
        "k": "Metrics",
        "v": [
         "Claims honoured %"
        ]
       }
      ]
     },
     {
      "name": "Retire",
      "status": "later",
      "what": "Fold into standard warranty once rivals match it, or retire tiers that do not move rebuy.",
      "cls": "H",
      "fields": [
       {
        "k": "Owner",
        "v": [
         "Portfolio council"
        ]
       },
       {
        "k": "Exit gate",
        "v": [
         "No measurable lift for 2 quarters"
        ]
       },
       {
        "k": "Metrics",
        "v": [
         "Cost vs retention"
        ]
       }
      ]
     }
    ]
   },
   {
    "type": "plc",
    "span": 2,
    "title": "Samsung portfolio on the product life cycle",
    "sub": "Placement is analyst judgement from reported results; hover a dot for the move",
    "cls": "C",
    "items": [
     {
      "name": "Memory (DRAM/HBM)",
      "short": "Memory",
      "stage": "Growth",
      "t": 0.7,
      "note": "₩106.5T OP in Q3 2026",
      "move": "Fund capacity, win HBM",
      "cls": "V"
     },
     {
      "name": "Galaxy S / Fold",
      "short": "Galaxy S",
      "stage": "Maturity",
      "note": "Premium share under Apple pressure",
      "move": "Win on ownership trust",
      "cls": "C"
     },
     {
      "name": "Galaxy A / M (India)",
      "short": "Galaxy A",
      "stage": "Decline",
      "t": 0.2,
      "note": "Sub-₹20k market −47%",
      "move": "Trim SKUs, protect margin",
      "cls": "C"
     },
     {
      "name": "Galaxy AI",
      "short": "AI",
      "stage": "Introduction",
      "t": 0.7,
      "note": "~400M devices, 42.7% satisfaction",
      "move": "Fix quality before reach",
      "cls": "V"
     },
     {
      "name": "TVs",
      "short": "TV",
      "stage": "Maturity",
      "t": 0.8,
      "note": "29.1% value share; TCL ties on units",
      "move": "Premium OLED, cut low end",
      "cls": "V"
     },
     {
      "name": "Appliances (India)",
      "short": "Appliances",
      "stage": "Growth",
      "t": 0.3,
      "note": "₹12,241 Cr FY26",
      "move": "Bundle with service",
      "cls": "V"
     }
    ],
    "source": "Samsung workbook Phases 1-4 (Notion, Dec 2026): Samsung Q3 2026 results, FY2025 report, Samsung India RoC filing, Counterpoint, Omdia, IDC, 91mobiles",
    "updated": "10 Dec 2026"
   }
  ]
 },
 {
  "id": "pm-upstream",
  "group": "Product management",
  "label": "Portfolio & Upstream Strategy",
  "status": "ready",
  "intro": "Upstream product management: where to play, which bets to fund and how the concept fits the portfolio.",
  "blocks": [
   {
    "type": "text",
    "title": "Strategic frame",
    "cls": "H",
    "source": "Samsung workbook Phases 1-4 (Notion, Dec 2026): Samsung Q3 2026 results, FY2025 report, Samsung India RoC filing, Counterpoint, Omdia, IDC, 91mobiles",
    "updated": "10 Dec 2026",
    "items": [
     {
      "head": "Where to play:",
      "body": "₹30k+ Galaxy buyers in India who keep phones 3+ years.",
      "cls": "H"
     },
     {
      "head": "How to win:",
      "body": "service network and memory profits no Android rival can match, turned into a visible promise.",
      "cls": "H"
     },
     {
      "head": "What not to do:",
      "body": "another AI assistant launch before fixing trust in the ones shipped.",
      "cls": "C"
     }
    ]
   },
   {
    "type": "table",
    "title": "Portfolio role",
    "cls": "C",
    "search": false,
    "cols": [
     {
      "key": "label",
      "label": "Business"
     },
     {
      "key": "role",
      "label": "Role"
     },
     {
      "key": "kpi",
      "label": "KPI to watch"
     }
    ],
    "rows": [
     {
      "label": "Memory",
      "role": "Group profit",
      "kpi": "DRAM price, HBM share"
     },
     {
      "label": "Galaxy phones",
      "role": "Brand and ecosystem",
      "kpi": "Rebuy rate, premium share"
     },
     {
      "label": "TV and appliances",
      "role": "Home ecosystem",
      "kpi": "Margin, attach rate"
     },
     {
      "label": "Services (Care+, Members)",
      "role": "Retention",
      "kpi": "Repair turnaround, NPS"
     }
    ],
    "source": "Samsung workbook Phases 1-4 (Notion, Dec 2026): Samsung Q3 2026 results, FY2025 report, Samsung India RoC filing, Counterpoint, Omdia, IDC, 91mobiles",
    "updated": "10 Dec 2026"
   },
   {
    "type": "cards",
    "span": 2,
    "title": "New product concepts to grow profit",
    "cls": "H",
    "cards": [
     {
      "head": "Galaxy Ownership Promise",
      "tag": "Lead concept · trust",
      "body": "Published update, battery, repair and trade-in promise per model.",
      "bullets": [
       "Lever: premium conversion and rebuy",
       "Evidence: loyalty 50.3% vs 70.2%",
       "Risk: service cost"
      ],
      "cls": "H"
     },
     {
      "head": "Repair Fast Lane",
      "tag": "Service",
      "body": "Pickup-and-drop with a 48-hour turnaround target in metro India.",
      "bullets": [
       "Lever: NPS",
       "Evidence: 43% call repair costly",
       "Risk: parts supply"
      ],
      "cls": "H"
     },
     {
      "head": "Galaxy AI quality reset",
      "tag": "AI",
      "body": "Fewer, better AI features with clear on-device privacy labels.",
      "bullets": [
       "Lever: satisfaction",
       "Evidence: 82% want transparency",
       "Risk: feature cuts read as retreat"
      ],
      "cls": "H"
     }
    ],
    "source": "Samsung workbook Phases 1-4 (Notion, Dec 2026): Samsung Q3 2026 results, FY2025 report, Samsung India RoC filing, Counterpoint, Omdia, IDC, 91mobiles",
    "updated": "10 Dec 2026",
    "sub": "Each states the profit lever, evidence and risk"
   },
   {
    "type": "cards",
    "span": 2,
    "title": "Does it need AI?",
    "cls": "H",
    "cards": [
     {
      "head": "Ownership promise",
      "tag": "No AI",
      "body": "Policy, service SLAs and a tracker page.",
      "bullets": [
       "Ship first"
      ],
      "cls": "H",
      "status": "done"
     },
     {
      "head": "Repair triage",
      "tag": "Some AI",
      "body": "Photo-based damage triage to quote and book faster.",
      "bullets": [
       "Human confirms quote"
      ],
      "cls": "H"
     },
     {
      "head": "Battery and slowdown alerts",
      "tag": "Mostly rules",
      "body": "Device telemetry with simple thresholds.",
      "bullets": [
       "AI only for tips"
      ],
      "cls": "H"
     }
    ],
    "source": "Samsung workbook Phases 1-4 (Notion, Dec 2026): Samsung Q3 2026 results, FY2025 report, Samsung India RoC filing, Counterpoint, Omdia, IDC, 91mobiles",
    "updated": "10 Dec 2026",
    "sub": "Decision gate for each concept"
   }
  ]
 },
 {
  "id": "pm-downstream",
  "group": "Product management",
  "label": "Downstream: GTM, Sales & Ops",
  "status": "ready",
  "intro": "Downstream product management: launch, positioning, pricing, sales enablement and operations for the ownership promise.",
  "blocks": [
   {
    "type": "cards",
    "span": 2,
    "title": "Go-to-market",
    "cls": "H",
    "cards": [
     {
      "head": "Positioning",
      "tag": "Message",
      "body": "'Buy once. Keep it great for years.'",
      "bullets": [
       "Proof: promise scorecard",
       "Channel: store shelf and box"
      ],
      "cls": "H"
     },
     {
      "head": "Pricing",
      "tag": "Free tier + Care+",
      "body": "Promise free on S and A5x series; Care+ upsell for accidental damage.",
      "bullets": [
       "Monetise via mix and attach"
      ],
      "cls": "H"
     },
     {
      "head": "Launch",
      "tag": "Staged",
      "body": "Metro India → all India → global.",
      "bullets": [
       "Holdout throughout"
      ],
      "cls": "H"
     }
    ],
    "source": "Samsung workbook Phases 1-4 (Notion, Dec 2026): Samsung Q3 2026 results, FY2025 report, Samsung India RoC filing, Counterpoint, Omdia, IDC, 91mobiles",
    "updated": "10 Dec 2026"
   },
   {
    "type": "cards",
    "span": 2,
    "title": "Sales and retail enablement",
    "cls": "H",
    "cards": [
     {
      "head": "Retail staff",
      "tag": "Enablement",
      "body": "Explain the promise in 30 seconds at the counter.",
      "bullets": [
       "Training, shelf talkers"
      ],
      "cls": "H"
     },
     {
      "head": "E-commerce partners",
      "tag": "Listings",
      "body": "Promise badge on Amazon and Flipkart listings.",
      "bullets": [
       "Same terms online and offline"
      ],
      "cls": "H"
     }
    ],
    "source": "Samsung workbook Phases 1-4 (Notion, Dec 2026): Samsung Q3 2026 results, FY2025 report, Samsung India RoC filing, Counterpoint, Omdia, IDC, 91mobiles",
    "updated": "10 Dec 2026"
   },
   {
    "type": "table",
    "title": "Operations runbook",
    "cls": "H",
    "search": false,
    "cols": [
     {
      "key": "label",
      "label": "Area"
     },
     {
      "key": "own",
      "label": "Owner"
     },
     {
      "key": "m",
      "label": "Metric"
     }
    ],
    "rows": [
     {
      "label": "Repair SLAs",
      "own": "Service ops",
      "m": "Turnaround days, first-time fix"
     },
     {
      "label": "Parts",
      "own": "Supply chain",
      "m": "Display and battery stock cover"
     },
     {
      "label": "Updates",
      "own": "Software",
      "m": "Patch on time %"
     },
     {
      "label": "Trade-in",
      "own": "Partnerships",
      "m": "Promised vs paid value"
     }
    ],
    "source": "Samsung workbook Phases 1-4 (Notion, Dec 2026): Samsung Q3 2026 results, FY2025 report, Samsung India RoC filing, Counterpoint, Omdia, IDC, 91mobiles",
    "updated": "10 Dec 2026",
    "span": 2
   }
  ]
 },
 {
  "id": "pm-systems",
  "group": "Product management",
  "label": "Internal & External Products",
  "status": "ready",
  "intro": "The internal systems (HRIS, CRM, ERP) and external platforms the concept depends on. Names are public or generic; Samsung's internal tools are not public.",
  "blocks": [
   {
    "type": "cards",
    "span": 2,
    "title": "Internal products",
    "cls": "H",
    "cards": [
     {
      "head": "HRIS",
      "tag": "People",
      "body": "Staffing service centres and training retail staff.",
      "bullets": [
       "Hiring for service technicians"
      ],
      "cls": "H"
     },
     {
      "head": "CRM",
      "tag": "Customers",
      "body": "Samsung account, Members app and service tickets.",
      "bullets": [
       "Single owner view per device"
      ],
      "cls": "H"
     },
     {
      "head": "ERP",
      "tag": "Finance and supply",
      "body": "Parts inventory, warranty cost and trade-in liabilities.",
      "bullets": [
       "Measures promise cost"
      ],
      "cls": "H"
     }
    ],
    "source": "Samsung workbook Phases 1-4 (Notion, Dec 2026): Samsung Q3 2026 results, FY2025 report, Samsung India RoC filing, Counterpoint, Omdia, IDC, 91mobiles",
    "updated": "10 Dec 2026"
   },
   {
    "type": "cards",
    "span": 2,
    "title": "External products and platforms",
    "cls": "H",
    "cards": [
     {
      "head": "Samsung Members",
      "tag": "Owners",
      "body": "Where the promise tracker lives.",
      "bullets": [],
      "cls": "H"
     },
     {
      "head": "Samsung Care+",
      "tag": "Service",
      "body": "Paid protection plan upsell.",
      "bullets": [],
      "cls": "H"
     },
     {
      "head": "Authorised service centres",
      "tag": "Partners",
      "body": "Deliver the repair SLA.",
      "bullets": [],
      "cls": "H"
     },
     {
      "head": "Marketplaces",
      "tag": "Retail",
      "body": "Amazon and Flipkart listings carry the badge.",
      "bullets": [],
      "cls": "H"
     }
    ],
    "source": "Samsung workbook Phases 1-4 (Notion, Dec 2026): Samsung Q3 2026 results, FY2025 report, Samsung India RoC filing, Counterpoint, Omdia, IDC, 91mobiles",
    "updated": "10 Dec 2026"
   }
  ]
 },
 {
  "id": "pm-voc",
  "group": "Product management",
  "label": "Voice of Customer & Research",
  "status": "ready",
  "intro": "What owners say today (desk evidence), and the research plan that will confirm or kill the concept.",
  "blocks": [
   {
    "type": "text",
    "title": "What we hear",
    "cls": "V",
    "source": "Samsung workbook Phases 1-4 (Notion, Dec 2026): Samsung Q3 2026 results, FY2025 report, Samsung India RoC filing, Counterpoint, Omdia, IDC, 91mobiles",
    "updated": "10 Dec 2026",
    "items": [
     {
      "head": "Owners:",
      "body": ">50% keep phones over 2 years (MySmartPrice); 43% call repair costly (Counterpoint, Xiaomi-commissioned).",
      "cls": "V"
     },
     {
      "head": "Loyalty:",
      "body": "50.3% would rebuy Samsung vs 70.2% Apple (91mobiles).",
      "cls": "V"
     },
     {
      "head": "AI:",
      "body": "42.7% satisfied with Galaxy AI vs 63.8% for Google (91mobiles).",
      "cls": "V"
     }
    ]
   },
   {
    "type": "table",
    "title": "Research plan (not yet run)",
    "cls": "H",
    "search": false,
    "cols": [
     {
      "key": "label",
      "label": "Method"
     },
     {
      "key": "n",
      "label": "Sample"
     },
     {
      "key": "q",
      "label": "Key question"
     }
    ],
    "rows": [
     {
      "label": "Survey",
      "n": "400 (India, ₹20k+ owners)",
      "q": "How long will you keep your next phone, and what worries you?"
     },
     {
      "label": "Interviews",
      "n": "12",
      "q": "Walk me through your last repair"
     },
     {
      "label": "Service audit",
      "n": "10 centres",
      "q": "Real turnaround and cost for a screen repair"
     },
     {
      "label": "Switcher interviews",
      "n": "6 (Samsung → Apple)",
      "q": "What made you leave?"
     }
    ],
    "source": "Samsung workbook Phases 1-4 (Notion, Dec 2026): Samsung Q3 2026 results, FY2025 report, Samsung India RoC filing, Counterpoint, Omdia, IDC, 91mobiles",
    "updated": "10 Dec 2026",
    "span": 2
   },
   {
    "type": "cards",
    "span": 2,
    "title": "Hypotheses to validate",
    "cls": "H",
    "cards": [
     {
      "head": "H1",
      "tag": "Problem",
      "body": "Owners worry about durability and repair more than features.",
      "bullets": [
       "Kill if <40% rank it top-3"
      ],
      "cls": "H"
     },
     {
      "head": "H2",
      "tag": "Value",
      "body": "A visible promise lifts premium conversion.",
      "bullets": [
       "Kill if no lift in A/B"
      ],
      "cls": "H"
     },
     {
      "head": "H3",
      "tag": "Business",
      "body": "Service cost is below the margin from extra rebuy.",
      "bullets": [
       "Kill if cost > 50% of uplift"
      ],
      "cls": "H"
     }
    ],
    "source": "Samsung workbook Phases 1-4 (Notion, Dec 2026): Samsung Q3 2026 results, FY2025 report, Samsung India RoC filing, Counterpoint, Omdia, IDC, 91mobiles",
    "updated": "10 Dec 2026"
   }
  ]
 },
 {
  "id": "pm-brief",
  "group": "Product management",
  "label": "Roadmap Brief & Risk",
  "status": "ready",
  "intro": "One-page roadmap brief and risk register for the ownership promise. Everything here is a plan, not a result.",
  "blocks": [
   {
    "type": "cards",
    "span": 2,
    "title": "Roadmap brief",
    "cls": "H",
    "cards": [
     {
      "head": "Now (0-3 months)",
      "tag": "Discover",
      "body": "Run survey, interviews and service audit.",
      "bullets": [
       "Draft promise terms per model"
      ],
      "cls": "H",
      "status": "now"
     },
     {
      "head": "Next (3-9 months)",
      "tag": "Build",
      "body": "Promise tracker in Members; Repair Fast Lane pilot in 2 metros.",
      "bullets": [],
      "cls": "H",
      "status": "next"
     },
     {
      "head": "Later (9-18 months)",
      "tag": "Scale",
      "body": "All India, then global Galaxy S launch.",
      "bullets": [],
      "cls": "H",
      "status": "later"
     }
    ],
    "source": "Samsung workbook Phases 1-4 (Notion, Dec 2026): Samsung Q3 2026 results, FY2025 report, Samsung India RoC filing, Counterpoint, Omdia, IDC, 91mobiles",
    "updated": "10 Dec 2026"
   },
   {
    "type": "table",
    "title": "Risk register",
    "cls": "H",
    "search": false,
    "cols": [
     {
      "key": "label",
      "label": "Risk"
     },
     {
      "key": "l",
      "label": "Likelihood"
     },
     {
      "key": "i",
      "label": "Impact"
     },
     {
      "key": "m",
      "label": "Mitigation"
     }
    ],
    "rows": [
     {
      "label": "Service cost overruns",
      "l": "Medium",
      "i": "High",
      "m": "Cap tiers; model claims rate first"
     },
     {
      "label": "Partners miss SLA",
      "l": "High",
      "i": "High",
      "m": "Pilot in 2 metros; penalties and incentives"
     },
     {
      "label": "Rivals copy",
      "l": "Medium",
      "i": "Medium",
      "m": "Lean on service network scale"
     },
     {
      "label": "Promise read as marketing",
      "l": "Medium",
      "i": "Medium",
      "m": "Publish a quarterly scorecard"
     }
    ],
    "source": "Samsung workbook Phases 1-4 (Notion, Dec 2026): Samsung Q3 2026 results, FY2025 report, Samsung India RoC filing, Counterpoint, Omdia, IDC, 91mobiles",
    "updated": "10 Dec 2026",
    "span": 2
   },
   {
    "type": "cards",
    "span": 2,
    "title": "Trade-offs documented",
    "cls": "H",
    "cards": [
     {
      "head": "Cost vs loyalty",
      "tag": "Core trade-off",
      "body": "Service spend now for rebuy later.",
      "bullets": [],
      "cls": "H"
     },
     {
      "head": "India vs global",
      "tag": "Focus",
      "body": "India first for scale of service network.",
      "bullets": [],
      "cls": "H"
     }
    ],
    "source": "Samsung workbook Phases 1-4 (Notion, Dec 2026): Samsung Q3 2026 results, FY2025 report, Samsung India RoC filing, Counterpoint, Omdia, IDC, 91mobiles",
    "updated": "10 Dec 2026"
   }
  ]
 },
 {
  "id": "pm-personas",
  "group": "Product management",
  "label": "Customer Personas",
  "status": "ready",
  "intro": "Proto-personas from desk research. Names are illustrative; they will be rebuilt from survey and interview data.",
  "blocks": [
   {
    "type": "personas",
    "span": 2,
    "title": "Samsung personas",
    "cls": "H",
    "personas": [
     {
      "name": "Rakesh Iyer",
      "segment": "Long-Haul Owner",
      "age": "41",
      "location": "Pune",
      "occupation": "Bank manager",
      "income": "₹18 LPA",
      "quote": "I'll pay for a good phone, but it has to last me four years.",
      "personality": [
       "Careful",
       "Loyal if treated well"
      ],
      "goals": [
       "Phone that stays fast",
       "Cheap, quick repair"
      ],
      "dreams": "Never think about his phone",
      "skill": 3,
      "skillLabel": "Everyday user",
      "frustrations": [
       "Slowdown after 2 years",
       "Service centre queues"
      ],
      "channels": [
       "Samsung store",
       "Flipkart"
      ],
      "features": [
       "Ownership promise",
       "Repair Fast Lane"
      ],
      "satisfaction": [
       "Kept his last Galaxy 4 years"
      ],
      "build": [
       "Promise tracker + pickup repair"
      ],
      "cls": "H",
      "basis": "Desk research proto-persona (not validated)"
     },
     {
      "name": "Ananya Sharma",
      "segment": "Upgrade Weigher",
      "age": "29",
      "location": "Bengaluru",
      "occupation": "Product designer",
      "income": "₹26 LPA",
      "quote": "Everyone at work has moved to iPhone. Give me a reason to stay.",
      "personality": [
       "Status-aware",
       "Researches a lot"
      ],
      "goals": [
       "Premium feel",
       "Good resale"
      ],
      "dreams": "Best camera without the Apple tax",
      "skill": 5,
      "skillLabel": "Power user",
      "frustrations": [
       "Resale value drops fast",
       "AI features feel half-done"
      ],
      "channels": [
       "YouTube reviews",
       "Amazon"
      ],
      "features": [
       "Trade-in value lock",
       "Galaxy AI quality reset"
      ],
      "satisfaction": [
       "Loves the Fold hinge"
      ],
      "build": [
       "Guaranteed trade-in value"
      ],
      "cls": "H",
      "basis": "Desk research proto-persona (not validated)"
     },
     {
      "name": "Kabir Khan",
      "segment": "AI-Curious Student",
      "age": "20",
      "location": "Lucknow",
      "occupation": "Engineering student",
      "income": "Family-funded, ₹25k budget",
      "quote": "I want the AI stuff, but only if it actually works.",
      "personality": [
       "Curious",
       "Price-sensitive"
      ],
      "goals": [
       "AI tools for study",
       "EMI-friendly price"
      ],
      "dreams": "A flagship-feel phone on a budget",
      "skill": 4,
      "skillLabel": "Frequent user",
      "frustrations": [
       "AI locked to expensive models",
       "Bloatware"
      ],
      "channels": [
       "Instagram",
       "Offline retailer"
      ],
      "features": [
       "Galaxy A with core AI"
      ],
      "satisfaction": [
       "Likes Samsung display"
      ],
      "build": [
       "Clear AI labels"
      ],
      "cls": "H",
      "basis": "Desk research proto-persona (not validated)"
     },
     {
      "name": "Meena Reddy",
      "segment": "Household Buyer",
      "age": "47",
      "location": "Hyderabad",
      "occupation": "School teacher",
      "income": "₹9 LPA",
      "quote": "I buy the TV, the fridge and the phones. I need one service number that works.",
      "personality": [
       "Practical",
       "Trusts big brands"
      ],
      "goals": [
       "Reliable appliances",
       "One service contact"
      ],
      "dreams": "No repair headaches at home",
      "skill": 2,
      "skillLabel": "Basic user",
      "frustrations": [
       "Separate service for each product",
       "Long waits"
      ],
      "channels": [
       "Local dealer",
       "Samsung store"
      ],
      "features": [
       "Household promise bundle"
      ],
      "satisfaction": [
       "Samsung fridge 8 years"
      ],
      "build": [
       "One promise across devices"
      ],
      "cls": "H",
      "basis": "Desk research proto-persona (not validated)"
     }
    ]
   }
  ]
 }
]
