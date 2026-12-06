import * as React from "react"
import { addPropertyControls, ControlType } from "framer"

// Case study library: search, category chips, filters, sort, saved list and a practice mode.
// Content comes from Priya's Notion (brand workbooks, Practice Cases DB, Teardowns DB), Dec 2026.
// Independent analysis; not affiliated with any company named.

const C = { bg: "#F7F3ED", card: "#FBF8F2", ink: "#141612", sub: "#5B584F", rule: "#DDD3C3", acc: "#8B1A1A", dark: "#141612", chip: "#EFE7DA" }
const SERIF = "'Fraunces', Georgia, serif"
const SANS = "'Manrope', system-ui, sans-serif"
const MONO = "'DM Mono', ui-monospace, monospace"

type Item = { id: string; cat: "brand" | "practice" | "teardown"; no: number; title: string; company: string; sector: string; tags: string[]; summary: string; mins: number; level: "Intro" | "Intermediate" | "Advanced"; slug?: string; prompt?: string; answer?: string; metric?: string; ai?: string; outcome?: string; era?: string; lesson?: string; principle?: string; cls: string }

const BRANDS: Item[] = [
    { id: "b-nike", cat: "brand", no: 1, title: "Nike: make the right shoe the obvious choice", company: "Nike", sector: "Consumer & retail", tags: ["Fit returns", "Personalisation", "AI gate"], summary: "Fit doubt drives returns in online running. An interactive dashboard with sourced financials, market sizing, a fit-return model and a Brand Autopsy.", mins: 18, level: "Advanced", slug: "nike", cls: "Verified + calculated + simulated" },
    { id: "b-cred", cat: "brand", no: 2, title: "CRED: one view of what I owe", company: "CRED", sector: "Fintech", tags: ["Credit", "UPI", "Monetisation"], summary: "Rewards for paying card bills, then lending. Revenue +16%, losses narrowing, growth slowing. Core problem: no single view of dues across cards, EMIs and loans.", mins: 15, level: "Advanced", slug: "cred", cls: "Verified + simulated" },
    { id: "b-zoho", cat: "brand", no: 3, title: "Zoho: a suite that can do everything", company: "Zoho", sector: "B2B SaaS", tags: ["Onboarding", "Suite adoption", "SMB"], summary: "1M+ customers, 55 apps, margins compressing. Small teams struggle with setup and cross-app answers.", mins: 15, level: "Intermediate", slug: "zoho", cls: "Verified + simulated" },
    { id: "b-duolingo", cat: "brand", no: 4, title: "Duolingo: streaks vs real progress", company: "Duolingo", sector: "EdTech", tags: ["Retention", "Subscriptions", "Gamification"], summary: "DAU +29% but paid conversion slipping. Learners keep streaks yet can't tell if they can hold a conversation.", mins: 14, level: "Intermediate", slug: "duolingo", cls: "Verified + simulated" },
    { id: "b-practo", cat: "brand", no: 5, title: "Practo: trust in the right doctor", company: "Practo", sector: "HealthTech", tags: ["Marketplace", "Trust", "Profitability"], summary: "First profitable year with conflicting revenue figures flagged. Patient and doctor journeys, marketplace trust. Not medical advice.", mins: 12, level: "Intermediate", slug: "practo", cls: "Verified + hypothesis" },
    { id: "b-mmt", cat: "brand", no: 6, title: "MakeMyTrip: wins the booking, loses the refund", company: "MakeMyTrip", sector: "TravelTech", tags: ["Post-booking", "AI agents", "Discounts"], summary: "Profitable scale leader with the Myra AI planner. Growth leans on discounts; the weak moment is after booking. Short-seller claims shown as allegations.", mins: 15, level: "Advanced", slug: "makemytrip", cls: "Verified + simulated" },
    { id: "b-sephora", cat: "brand", no: 7, title: "Sephora: data into advice", company: "Sephora", sector: "Beauty retail", tags: ["Loyalty", "Discovery", "Shade match"], summary: "80M+ members and 14M reviews, yet shoppers can't tell what suits them online. Financials are the LVMH Selective Retailing segment, labelled as a stand-in.", mins: 15, level: "Intermediate", slug: "sephora", cls: "Verified + simulated" },
    { id: "b-swiggy", cat: "brand", no: 8, title: "Swiggy: hyperlocal at scale", company: "Swiggy", sector: "Food & quick commerce", tags: ["Unit economics", "Quick commerce", "Delivery"], summary: "Food delivery, Instamart and delivery partner operations. Research complete; dashboard in progress.", mins: 15, level: "Advanced", slug: "swiggy", cls: "Verified + simulated" },
]

const PRACTICE: Item[] = [
    { no: 1, title: "Reviving dormant users of a habit tracker", company: "Habit tracker app", sector: "Growth & retention", tags: ["Funnel", "JTBD", "RICE"], ai: "Partly", answer: "Treat dormancy as a broken-streak shame problem: a guilt-free 'fresh start' comeback flow plus smaller habits, triggered by lifecycle state, not generic push spam.", metric: "Weekly active habit completers (≥1 habit on ≥3 days/week)" },
    { no: 2, title: "Designing a universal remote for the household", company: "Universal remote", sector: "Hardware & IoT", tags: ["CIRCLES", "Kano", "RICE"], ai: "Partly", answer: "Design for the household, not the gadget fan: one remote that controls TV, set-top box and soundbar by 'activity' (Watch TV, Netflix, Music), with a phone app for setup and voice as a backup, not the default.", metric: "% of households using it as the only remote 30 days after setup" },
    { no: 3, title: "Building a content engine for a SaaS startup", company: "SaaS startup", sector: "Content & marketing", tags: ["Funnel", "Opportunity tree", "RICE"], ai: "Partly", answer: "A content engine is a system, not more posts: one research-backed pillar piece a week, repurposed into 8-10 formats, with a feedback loop from performance data to the next brief.", metric: "Qualified leads attributed to content per month" },
    { no: 4, title: "Designing an AI co-pilot for a support team", company: "Support team", sector: "AI copilot", tags: ["JTBD", "Eval rubric", "RICE"], ai: "Yes", answer: "Start with an agent-assist co-pilot (suggested replies grounded in the help centre and past tickets, plus auto-summaries), not a customer-facing bot; humans stay in the loop and every suggestion is measured.", metric: "Tickets resolved per agent-hour at equal or better CSAT" },
    { no: 5, title: "User insights for a 'Buy Now' button", company: "Amazon", sector: "User research", tags: ["Funnel", "JTBD", "Opportunity tree"], ai: "Partly", answer: "Mixed-method study: funnel data shows where 'Buy Now' is skipped, then intercepts and interviews explain why (trust in default address and payment, no review step, price comparison). Output is a ranked insight list with testable fixes.", metric: "Buy Now taps that complete an order without cancellation or return" },
    { no: 6, title: "How to evaluate an AI support bot", company: "AI support bot", sector: "AI evaluation", tags: ["Eval rubric", "HEART"], ai: "Yes", answer: "Evaluate in four layers: offline golden-set rubric (accuracy, groundedness, safety), human review, online business metrics (resolution, CSAT, escalation) and continuous monitoring, with a launch bar for each.", metric: "Correct, fully resolved conversations without handoff, at CSAT ≥ human baseline" },
    { no: 7, title: "Designing a resume parser for LinkedIn", company: "LinkedIn", sector: "AI / ML product", tags: ["CIRCLES", "Eval rubric", "RICE"], ai: "Yes", answer: "Let members upload a resume and get a pre-filled, editable profile in under a minute: hybrid parser (layout extraction + LLM field mapping to the skills and titles taxonomy), per-field confidence, and the member confirms every field.", metric: "% of uploads that become a published profile section with ≥90% of fields kept" },
    { no: 8, title: "Designing a fair GenAI resume screener", company: "HR tech", sector: "AI / ML product", tags: ["JTBD", "Eval rubric", "RICE"], ai: "Yes", answer: "Build an assistive screener, not an auto-reject tool: it scores resumes against must-haves the recruiter sets, explains each match with evidence, a human makes every reject decision, and bias audits are a launch gate.", metric: "Recruiter hours per quality hire, with no adverse impact across groups" },
].map((p) => ({ ...p, id: "p-" + p.no, cat: "practice" as const, summary: "Practice prompt. Try your own answer first, then reveal mine.", mins: 8, level: (p.ai === "Yes" ? "Advanced" : "Intermediate") as any, cls: "Strategic hypothesis" }))

const TEARDOWNS: Item[] = [
    { no: 1, company: "Netflix", title: "Netflix: streaming shift and personalisation", era: "2006-2017", outcome: "Win", tags: ["Business model shift"], lesson: "Netflix cannibalised its own DVD business before a rival could (though the 2011 Qwikster split showed a right strategy can fail on customer experience), then made personalisation its moat.", principle: "Disrupt yourself early; sequence the change around the customer, not the org chart." },
    { no: 2, company: "Slack", title: "Slack: onboarding to the 'aha' moment", era: "2013-2016", outcome: "Win", tags: ["Onboarding & activation"], lesson: "Slack treated onboarding as getting a whole team to its activation threshold (it publicly cited ~2,000 messages as the point teams tended to stick), not a tour for one user.", principle: "Find the activation metric that predicts retention, then design every first-run step to reach it." },
    { no: 3, company: "Airbnb", title: "Airbnb: platform evolution and Categories", era: "2008-2025", outcome: "Mixed", tags: ["Discovery & UX"], lesson: "Airbnb grew by solving trust first, then widened the job from 'cheap bed' to experiences; 2022 Categories shifted search to 'what kind of stay', creating demand but slowing users who already know where they're going.", principle: "Change the question users start with, and you can create demand rather than only serve it." },
    { no: 4, company: "Instagram", title: "Instagram: winning through simplicity", era: "2010-2012", outcome: "Win", tags: ["Product simplicity"], lesson: "Instagram began as Burbn, a cluttered check-in app; the founders cut everything except photos and filters, and simplicity drove growth to the 2012 Facebook acquisition.", principle: "Find the one behaviour users love and remove everything else." },
    { no: 5, company: "Microsoft, Slack", title: "Teams vs Slack: distribution beats features", era: "2017-2025", outcome: "Mixed", tags: ["Distribution & bundling"], lesson: "Teams overtook Slack on users mainly through bundling with Office 365; regulators later forced unbundling, showing distribution advantage can carry legal risk.", principle: "Distribution often beats product, but the best product still keeps the most loyal users." },
    { no: 6, company: "Tata Motors", title: "Tata Nano: when the cheapest product fails", era: "2008-2018", outcome: "Miss", tags: ["Price-led innovation"], lesson: "An engineering success at ~₹1 lakh, but 'cheapest car' clashed with what Indian buyers want a car to say about them; production ended in 2018.", principle: "Customers buy what a product says about them, not only what it costs." },
    { no: 7, company: "Spotify", title: "Spotify: squads, tribes and the model myth", era: "2012-2020", outcome: "Mixed", tags: ["Org design"], lesson: "The squad/tribe model gave small teams autonomy, but ex-Spotify engineers later said it was an aspiration never fully implemented; copying the chart without the culture fails.", principle: "Copy principles (autonomy + alignment), not org charts." },
    { no: 8, company: "Apple", title: "iPhone: orchestrating a category", era: "2007-2008", outcome: "Win", tags: ["Category creation"], lesson: "The iPhone combined existing tech into one simple experience, then opened the App Store in 2008 so developers multiplied its value.", principle: "Integrate, don't just invent: own the end-to-end experience, then open a platform." },
    { no: 9, company: "Tesla", title: "Tesla Model 3: from vision to mass market", era: "2016-2019", outcome: "Mixed", tags: ["Business model shift"], lesson: "The 'expensive car first' plan created huge pre-orders, but over-automated factories caused 'production hell'; demand strategy right, operations plan not.", principle: "Validate demand early, but scale operations step by step." },
    { no: 10, company: "Google", title: "Google Search: relevance as the product", era: "1998-2024", outcome: "Win", tags: ["Algorithms & personalisation"], lesson: "Google won with relevance, a clean page and speed, then aligned revenue with useful results through relevance-ranked ads; dominance later brought antitrust rulings and AI-answer disruption.", principle: "Make the core metric 'did the user find what they needed?', and align monetisation with it." },
    { no: 11, company: "Amazon", title: "Amazon Prime: a loyalty flywheel", era: "2005-2025", outcome: "Win", tags: ["Ecosystem & loyalty"], lesson: "Prime turned free shipping into a paid membership that changes behaviour, then kept stacking value; in 2025 Amazon settled an FTC case over sign-up and cancellation design.", principle: "Remove the per-transaction pain, charge once, keep stacking value, but don't trap users." },
    { no: 12, company: "The Coca-Cola Company", title: "New Coke: perception beats taste tests", era: "1985", outcome: "Miss", tags: ["Change management"], lesson: "New Coke won blind taste tests but the research measured taste, not attachment; 'Classic' came back within about three months.", principle: "Test the real decision, not a proxy." },
    { no: 13, company: "Facebook (Meta)", title: "News Feed: backlash to core product", era: "2006-2018", outcome: "Win", tags: ["Change management"], lesson: "News Feed sparked a privacy revolt yet usage rose; Facebook kept it and added controls within days. Users rejected the surprise, not the value.", principle: "Big changes need user control and clear explanation." },
    { no: 14, company: "Microsoft", title: "Windows 8: innovation vs familiarity", era: "2012-2015", outcome: "Miss", tags: ["Change management"], lesson: "A touch-first interface removed the Start button for mouse-and-keyboard users; Windows 8.1 brought it back and Windows 10 restored the Start menu.", principle: "Don't make core users pay for a new segment; offer a bridge, not a cliff." },
    { no: 15, company: "Uber", title: "Uber surge: economics vs perception", era: "2012-2016", outcome: "Mixed", tags: ["Pricing"], lesson: "Surge balanced supply and demand, but visible multipliers in emergencies felt like gouging; Uber added emergency caps and moved to upfront fares.", principle: "A pricing model that is economically right still needs to feel fair." },
].map((t) => ({ ...t, id: "t-" + t.no, cat: "teardown" as const, sector: t.tags[0], summary: t.lesson, mins: 5, level: "Intro" as const, cls: "Public history + analyst opinion" }))

const ALL: Item[] = [...BRANDS, ...PRACTICE, ...TEARDOWNS]
const CATS = [ { k: "all", label: "All" }, { k: "brand", label: "Brand dashboards" }, { k: "practice", label: "Practice cases" }, { k: "teardown", label: "Teardowns" } ]
const CAT_LABEL: any = { brand: "Brand dashboard", practice: "Practice case", teardown: "Teardown" }

function Chip({ on, children, onClick, title }: any) {
    return <button type="button" title={title} onClick={onClick} style={{ fontFamily: MONO, fontSize: 12, letterSpacing: "0.04em", textTransform: "uppercase", padding: "8px 14px", borderRadius: 999, border: "1px solid " + (on ? C.ink : C.rule), background: on ? C.ink : "transparent", color: on ? C.bg : C.ink, cursor: "pointer", whiteSpace: "nowrap" }}>{children}</button>
}

function Card({ it, live, saved, toggleSave, done, toggleDone }: any) {
    const [open, setOpen] = React.useState(false)
    const [shown, setShown] = React.useState(false)
    const isLive = it.cat === "brand" && live.indexOf(it.slug) >= 0
    const tone = it.outcome === "Win" ? "#2F5D3A" : it.outcome === "Miss" ? C.acc : "#7A5A1E"
    return (
        <article style={{ background: C.card, border: "1px solid " + C.rule, padding: 20, display: "flex", flexDirection: "column", gap: 10, minHeight: 230 }}>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", gap: 8 }}>
                <span style={{ fontFamily: MONO, fontSize: 11, color: C.acc, letterSpacing: "0.08em", textTransform: "uppercase" }}>{String(it.no).padStart(2, "0")} / {CAT_LABEL[it.cat]}</span>
                <span style={{ display: "flex", gap: 6 }}>
                    <button type="button" aria-pressed={done} title={done ? "Marked as read" : "Mark as read"} onClick={() => toggleDone(it.id)} style={iconBtn(done)}>{done ? "✓ Read" : "Mark read"}</button>
                    <button type="button" aria-pressed={saved} title={saved ? "Remove from saved" : "Save for later"} onClick={() => toggleSave(it.id)} style={iconBtn(saved)}>{saved ? "★ Saved" : "☆ Save"}</button>
                </span>
            </div>
            <div style={{ fontFamily: MONO, fontSize: 11, color: C.sub, textTransform: "uppercase", letterSpacing: "0.06em" }}>{it.company} · {it.sector}{it.era ? " · " + it.era : ""}</div>
            <h3 style={{ fontFamily: SERIF, fontSize: 22, lineHeight: 1.2, margin: 0, color: C.ink, fontWeight: 600 }}>{it.title}</h3>
            <p style={{ fontFamily: SANS, fontSize: 14, lineHeight: 1.55, color: C.sub, margin: 0 }}>{it.summary}</p>
            <div style={{ display: "flex", flexWrap: "wrap", gap: 6 }}>
                {it.tags.map((t: string) => <span key={t} style={{ fontFamily: SANS, fontSize: 11, padding: "3px 8px", background: C.chip, color: C.ink }}>{t}</span>)}
                {it.outcome ? <span style={{ fontFamily: SANS, fontSize: 11, padding: "3px 8px", border: "1px solid " + tone, color: tone }}>{it.outcome}</span> : null}
                {it.ai ? <span style={{ fontFamily: SANS, fontSize: 11, padding: "3px 8px", border: "1px solid " + C.rule, color: C.sub }}>AI needed: {it.ai}</span> : null}
            </div>
            <div style={{ fontFamily: MONO, fontSize: 11, color: C.sub }}>{it.mins} min · {it.level} · {it.cls}</div>
            {open && it.cat === "teardown" ? (
                <div style={{ borderTop: "1px solid " + C.rule, paddingTop: 10, fontFamily: SANS, fontSize: 14, lineHeight: 1.55, color: C.ink }}>
                    <b>PM principle:</b> {it.principle}
                </div>
            ) : null}
            {open && it.cat === "practice" ? (
                <div style={{ borderTop: "1px solid " + C.rule, paddingTop: 10, display: "flex", flexDirection: "column", gap: 8, fontFamily: SANS, fontSize: 14, lineHeight: 1.55, color: C.ink }}>
                    <div><b>Your turn:</b> how would you approach "{it.title.toLowerCase()}"? Clarify the goal, pick a user, choose a metric, then compare options.</div>
                    {!shown ? <button type="button" onClick={() => setShown(true)} style={primaryBtn}>Reveal my answer</button> : (
                        <div style={{ background: C.chip, padding: 12 }}>
                            <div>{it.answer}</div>
                            <div style={{ marginTop: 6 }}><b>North-star metric:</b> {it.metric}</div>
                            <div style={{ marginTop: 6, fontFamily: MONO, fontSize: 11, color: C.sub }}>Strategic hypothesis, written as practice; not a company's real plan.</div>
                        </div>
                    )}
                </div>
            ) : null}
            <div style={{ marginTop: "auto", paddingTop: 6 }}>
                {it.cat === "brand" ? (
                    isLive ? <a href={"/brands/" + it.slug} style={linkStyle}>Open the dashboard ↗</a> : <span style={{ fontFamily: SANS, fontSize: 13, color: C.sub }}>Dashboard being published</span>
                ) : (
                    <button type="button" aria-expanded={open} onClick={() => setOpen(!open)} style={{ ...linkStyle, background: "none", border: "none", padding: 0, cursor: "pointer" }}>{open ? "Show less ↑" : it.cat === "practice" ? "Try this case ↓" : "Read the lesson ↓"}</button>
                )}
            </div>
        </article>
    )
}

const linkStyle: any = { fontFamily: SANS, fontSize: 13, fontWeight: 700, color: C.ink, textDecoration: "underline", textUnderlineOffset: 3 }
const primaryBtn: any = { alignSelf: "flex-start", fontFamily: SANS, fontSize: 13, fontWeight: 700, padding: "8px 16px", borderRadius: 999, border: "none", background: C.ink, color: C.bg, cursor: "pointer" }
const iconBtn = (on: boolean): any => ({ fontFamily: SANS, fontSize: 11, padding: "3px 8px", borderRadius: 999, border: "1px solid " + (on ? C.ink : C.rule), background: on ? C.ink : "transparent", color: on ? C.bg : C.sub, cursor: "pointer" })

function useStored(key: string): [string[], (id: string) => void] {
    const [v, setV] = React.useState<string[]>([])
    React.useEffect(() => { try { const s = window.localStorage.getItem(key); if (s) setV(JSON.parse(s)) } catch (e) {} }, [key])
    const toggle = (id: string) => setV((cur) => { const n = cur.indexOf(id) >= 0 ? cur.filter((x) => x !== id) : [...cur, id]; try { window.localStorage.setItem(key, JSON.stringify(n)) } catch (e) {} return n })
    return [v, toggle]
}

/**
 * @framerSupportedLayoutWidth fixed
 * @framerSupportedLayoutHeight auto
 */
export default function CaseLibrary(props: any) {
    const live = String(props.liveBrands || "").split(",").map((s) => s.trim().toLowerCase()).filter(Boolean)
    const [cat, setCat] = React.useState(props.startCategory || "all")
    const [q, setQ] = React.useState("")
    const [sector, setSector] = React.useState("all")
    const [level, setLevel] = React.useState("all")
    const [sort, setSort] = React.useState("featured")
    const [onlySaved, setOnlySaved] = React.useState(false)
    const [saved, toggleSave] = useStored("pg-library-saved")
    const [done, toggleDone] = useStored("pg-library-read")

    const pool = ALL.filter((i) => cat === "all" || i.cat === cat)
    const sectors = Array.from(new Set(pool.map((i) => i.sector))).sort()
    const ql = q.trim().toLowerCase()
    let rows = pool.filter((i) => (sector === "all" || i.sector === sector) && (level === "all" || i.level === level) && (!onlySaved || saved.indexOf(i.id) >= 0) && (!ql || [i.title, i.company, i.sector, i.summary, i.tags.join(" "), i.principle || "", i.answer || ""].join(" ").toLowerCase().indexOf(ql) >= 0))
    if (sort === "short") rows = rows.slice().sort((a, b) => a.mins - b.mins)
    if (sort === "az") rows = rows.slice().sort((a, b) => a.company.localeCompare(b.company))
    if (sort === "unread") rows = rows.slice().sort((a, b) => (done.indexOf(a.id) >= 0 ? 1 : 0) - (done.indexOf(b.id) >= 0 ? 1 : 0))
    const counts: any = { all: ALL.length, brand: BRANDS.length, practice: PRACTICE.length, teardown: TEARDOWNS.length }
    const sel: any = { fontFamily: SANS, fontSize: 13, padding: "9px 10px", border: "1px solid " + C.rule, background: C.card, color: C.ink, borderRadius: 0 }
    const reset = () => { setQ(""); setSector("all"); setLevel("all"); setOnlySaved(false); setSort("featured") }

    return (
        <div style={{ width: "100%", background: C.bg, fontFamily: SANS, color: C.ink, display: "flex", flexDirection: "column", gap: 20 }}>
            <div style={{ display: "flex", flexWrap: "wrap", gap: 8 }} role="tablist" aria-label="Case study categories">
                {CATS.map((c) => <Chip key={c.k} on={cat === c.k} onClick={() => { setCat(c.k); setSector("all") }}>{c.label} · {counts[c.k]}</Chip>)}
            </div>
            <div style={{ display: "flex", flexWrap: "wrap", gap: 10, alignItems: "center" }}>
                <input aria-label="Search case studies" value={q} onChange={(e) => setQ(e.target.value)} placeholder="Search companies, topics, frameworks…" style={{ ...sel, flex: "1 1 280px", fontSize: 14 }} />
                <select aria-label="Filter by sector" value={sector} onChange={(e) => setSector(e.target.value)} style={sel}><option value="all">All sectors</option>{sectors.map((s) => <option key={s} value={s}>{s}</option>)}</select>
                <select aria-label="Filter by depth" value={level} onChange={(e) => setLevel(e.target.value)} style={sel}><option value="all">Any depth</option><option>Intro</option><option>Intermediate</option><option>Advanced</option></select>
                <select aria-label="Sort" value={sort} onChange={(e) => setSort(e.target.value)} style={sel}><option value="featured">Sort: featured</option><option value="short">Sort: shortest read</option><option value="az">Sort: company A-Z</option><option value="unread">Sort: unread first</option></select>
                <Chip on={onlySaved} onClick={() => setOnlySaved(!onlySaved)} title="Show only saved items">★ Saved · {saved.length}</Chip>
            </div>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", fontFamily: MONO, fontSize: 12, color: C.sub }}>
                <span>{rows.length} of {pool.length} shown · {done.length} read · saved and read marks stay in this browser only</span>
                {(q || sector !== "all" || level !== "all" || onlySaved || sort !== "featured") ? <button type="button" onClick={reset} style={{ ...linkStyle, background: "none", border: "none", cursor: "pointer", fontSize: 12 }}>Clear filters</button> : null}
            </div>
            {rows.length === 0 ? <div style={{ padding: 40, border: "1px dashed " + C.rule, textAlign: "center", color: C.sub }}>Nothing matches. Try another word or clear the filters.</div> : (
                <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(320px, 1fr))", gap: 16 }}>
                    {rows.map((it) => <Card key={it.id} it={it} live={live} saved={saved.indexOf(it.id) >= 0} toggleSave={toggleSave} done={done.indexOf(it.id) >= 0} toggleDone={toggleDone} />)}
                </div>
            )}
            <p style={{ fontFamily: MONO, fontSize: 11, color: C.sub, margin: 0 }}>Independent analysis by Priya Garg. Not affiliated with, endorsed by or commissioned by any company named. Teardowns draw on public history; practice cases are hypotheses written for practice.</p>
        </div>
    )
}

addPropertyControls(CaseLibrary, {
    liveBrands: { type: ControlType.String, title: "Live brand pages", defaultValue: "nike", description: "Comma-separated slugs with a published /brands/<slug> page" },
    startCategory: { type: ControlType.Enum, title: "Start on", options: ["all", "brand", "practice", "teardown"], optionTitles: ["All", "Brand dashboards", "Practice cases", "Teardowns"], defaultValue: "all" },
})
