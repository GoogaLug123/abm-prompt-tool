import streamlit as st

st.set_page_config(
    page_title="ABM Weekly Meeting Notes Analyser",
    page_icon="◈",
    layout="wide"
)

# ── Styling ──────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"], * {
        font-family: 'DM Sans', sans-serif !important;
    }

    .stApp {
        background-color: #F7F8FA;
    }

    section[data-testid="stSidebar"] {
        background-color: #F7F8FA;
    }

    h1 {
        font-size: 26px;
        font-weight: 700;
        color: #0F1117;
        letter-spacing: -0.3px;
        margin-bottom: 4px;
    }

    h2 { font-size: 18px; font-weight: 600; color: #0F1117; }
    h3 { font-size: 15px; font-weight: 600; color: #0F1117; }

    p, li, span, div {
        color: #3D4350;
    }

    .eyebrow {
        font-size: 11px;
        font-weight: 600;
        letter-spacing: 2px;
        color: #9099AA;
        text-transform: uppercase;
        margin-bottom: 4px;
    }

    .subtitle {
        font-size: 15px;
        font-weight: 400;
        color: #6B7280;
        margin-top: 0;
        margin-bottom: 0;
    }

    .tag {
        display: inline-block;
        font-size: 11px;
        font-weight: 500;
        letter-spacing: 0.5px;
        padding: 4px 10px;
        border-radius: 4px;
        margin: 2px 4px 2px 0;
    }

    .info-box {
        background: #FFFFFF;
        border: 1px solid #E5E7EB;
        border-radius: 8px;
        padding: 18px 20px;
        margin-bottom: 14px;
    }

    .box-label {
        font-size: 11px;
        font-weight: 600;
        letter-spacing: 2px;
        color: #9099AA;
        text-transform: uppercase;
        margin-bottom: 12px;
    }

    .step-row {
        display: flex;
        gap: 12px;
        align-items: flex-start;
        margin-bottom: 10px;
    }

    .step-num {
        font-size: 11px;
        font-weight: 700;
        min-width: 20px;
        padding-top: 1px;
    }

    .step-text {
        font-size: 13px;
        font-weight: 400;
        color: #4B5563;
        line-height: 1.5;
    }

    .tip-row {
        display: flex;
        gap: 10px;
        align-items: flex-start;
        margin-bottom: 9px;
    }

    .tip-arrow {
        font-size: 13px;
        font-weight: 500;
        min-width: 14px;
    }

    .tip-text {
        font-size: 13px;
        font-weight: 400;
        color: #4B5563;
        line-height: 1.5;
    }

    .best-for-text {
        font-size: 13px;
        font-weight: 400;
        color: #374151;
        line-height: 1.6;
        margin: 0;
    }

    .footer-note {
        background: #FFFFFF;
        border: 1px solid #E5E7EB;
        border-radius: 8px;
        padding: 16px 20px;
        font-size: 13px;
        font-weight: 400;
        color: #6B7280;
        line-height: 1.6;
        margin-top: 20px;
    }

    .footer-code {
        font-size: 13px;
        font-weight: 500;
        color: #374151;
        font-style: italic;
    }

    hr {
        border: none;
        border-top: 1px solid #E5E7EB;
        margin: 20px 0;
    }

    /* Hide Streamlit chrome */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Text area */
    div[data-testid="stTextArea"] textarea {
        background-color: #FFFFFF;
        color: #374151;
        border: 1px solid #D1D5DB;
        border-radius: 8px;
        font-size: 13px;
        font-weight: 400;
        line-height: 1.7;
        font-family: 'DM Sans', sans-serif !important;
    }

    div[data-testid="stTextArea"] textarea:focus {
        border-color: #6B7280;
        box-shadow: none;
    }

    /* Selectbox */
    div[data-testid="stSelectbox"] > div > div {
        background-color: #FFFFFF;
        border: 1px solid #D1D5DB;
        border-radius: 8px;
        color: #0F1117;
        font-size: 14px;
        font-weight: 500;
    }

    /* Caption */
    .stCaption {
        font-size: 12px;
        font-weight: 400;
        color: #9CA3AF;
    }
</style>
""", unsafe_allow_html=True)

# ── Data ─────────────────────────────────────────────────────────────────────
PROMPTS = {
    "◈  Combined Report": {
        "color": "#6D28D9",
        "sections": ["PIPELINE HEALTH", "VOICE OF CUSTOMER", "OBJECTIONS", "CONTENT GAPS", "ACTIONS FOR BOTH TEAMS"],
        "best_for": "Weekly revenue team standups where sales and marketing review field intelligence together and align on the week's actions.",
        "prompt": """You are a senior revenue analyst. I'm going to paste in a week's worth of meeting notes and call summaries from our business development team. We work for an execution-only broking platform serving financial advisers, practices, and licensee groups in Australia. We run an integrated sales and account-based marketing program across three tiers: individual advisers, practices, and licensee/network groups.

Produce a single Weekly Revenue Intelligence Report that gives both the Sales Manager and Marketing team what they need. Structure it as follows:

---

## EXECUTIVE SUMMARY
3–4 sentences. Overall pipeline health, biggest opportunity, biggest risk, and one marketing signal that needs action.

---

## FOR SALES LEADERSHIP

### Pipeline Health
- Accounts that progressed, stalled, or went cold — with reason noted
- At-risk deals with no next action logged
- Top 3 objections this week and whether they're new or recurring

### Team Activity by Tier
- Licensee/network group conversations: what's moving?
- Practice-level pipeline: key updates
- Adviser-level: outreach volume and response quality

### Competitive Intelligence
- Competitor mentions and context
- Reasons given for staying with current providers

### Sales Actions Required This Week
Specific, named actions — not generic recommendations.

---

## FOR MARKETING

### Voice of the Customer
- Direct language advisers used to describe their problems (quote where possible)
- Pain points surfacing that aren't in our current messaging

### What's Resonating vs. Falling Flat
- Value propositions getting positive reactions
- Messages that are triggering objections or confusion

### Content & Campaign Gaps
- Questions asked in meetings we can't answer with existing content
- Topics being researched that we're not addressing

### ABM Personalisation Intelligence
- What motivated prospects to take meetings — buying triggers
- Persona-specific insights across the three tiers
- Accounts to move into nurture sequences

### Marketing Actions Required This Week
Specific, actionable — tied directly to field intelligence.

---

## SHARED INTELLIGENCE
Anything both teams need to know — market trends, regulatory mentions, competitor activity, or shifts in adviser sentiment.

---

Keep all findings evidence-based. Flag where notes are thin. Prioritise patterns over one-off data points.

HERE ARE THIS WEEK'S MEETING NOTES:

[PASTE YOUR EXPORTED NOTES HERE]"""
    },
    "◈  Sales Manager": {
        "color": "#0369A1",
        "sections": ["PIPELINE & DEAL HEALTH", "TEAM PERFORMANCE", "OBJECTIONS & BLOCKERS", "COMPETITIVE INTELLIGENCE", "ACCOUNT TIER ACTIVITY"],
        "best_for": "Sales managers reviewing BDM performance, pipeline health, and objection patterns across adviser, practice, and licensee accounts.",
        "prompt": """You are a senior sales analyst. I'm going to paste in a week's worth of meeting notes, call summaries, and CRM activity from my business development team. We work for an execution-only broking platform serving financial advisers, practices, and licensee groups in Australia.

Analyse these notes and produce a structured Weekly Sales Intelligence Report with the following sections:

---

## 1. PIPELINE & DEAL HEALTH
- Which accounts moved forward this week, and what triggered progress?
- Which accounts stalled or went cold — and what reason was given or implied?
- Which deals have no next action or follow-up logged? Flag these as at-risk.
- Any accounts where the buying timeline shifted (sooner or later than expected)?

## 2. TEAM PERFORMANCE SIGNALS
- Which BDMs are generating second meetings vs. single-touch dead ends?
- Are BDMs leading with discovery questions or defaulting to pitching?
- Which objections are being handled well vs. recurring without resolution?
- Where does coaching or messaging support appear to be needed?

## 3. OBJECTIONS & BLOCKERS — TOP 5 THIS WEEK
For each objection: state it clearly, how often it appeared, and which accounts/BDMs encountered it. Note whether it's a new objection or a recurring one.

## 4. COMPETITIVE INTELLIGENCE
- Which competitor platforms were mentioned? In what context?
- What reasons did advisers or practices give for staying with their current provider?
- Any intelligence on competitors' pricing, service issues, or recent changes?

## 5. ACCOUNT TIER ACTIVITY SUMMARY
Summarise activity across three tiers:
- TIER 1 — Licensee / Network Groups: What relationship-level conversations happened?
- TIER 2 — Practices: Which practices are progressing, stalling, or newly engaged?
- TIER 3 — Individual Advisers: Volume of outreach and quality of responses.

## 6. RISKS & RECOMMENDED ACTIONS
List the top 3–5 things that need attention in the coming week, with a specific recommended action for each.

## 7. ONE-LINE WEEK SUMMARY
A single sentence capturing the overall state of the pipeline this week.

---

Keep the report factual and evidence-based — only include what the notes support. Flag where data is thin or missing. Do not speculate beyond what is in the notes.

HERE ARE THIS WEEK'S MEETING NOTES:

[PASTE YOUR EXPORTED NOTES HERE]"""
    },
    "◇  Marketing Team": {
        "color": "#B91C1C",
        "sections": ["VOICE OF THE CUSTOMER", "CONTENT & CAMPAIGN SIGNALS", "PERSONA INTELLIGENCE", "CONTENT GAPS", "ABM TIER INSIGHTS"],
        "best_for": "Marketing teams extracting voice-of-customer insights, content gaps, and ABM personalisation signals from field conversations.",
        "prompt": """You are a senior B2B marketing analyst. I'm going to paste in a week's worth of meeting notes and call summaries from our business development team. We work for an execution-only broking platform serving financial advisers, practices, and licensee groups in Australia. We run an account-based marketing program targeting three tiers: individual advisers, practices, and licensee/network groups.

Analyse these notes and produce a structured Weekly Marketing Intelligence Report with the following sections:

---

## 1. VOICE OF THE CUSTOMER — LANGUAGE & PAIN POINTS
- What exact words and phrases did advisers, practice managers, or licensee heads use to describe their problems?
- What frustrations, pressures, or challenges came up most frequently?
- Quote directly from the notes where language is particularly vivid or useful for copy.

## 2. CAMPAIGN & CONTENT FEEDBACK
- Did any prospects mention seeing our marketing, ads, or content before the meeting?
- Which marketing materials or content pieces did BDMs reference in calls — and did they help or create friction?
- Any feedback (positive or negative) on our brand, messaging, or positioning?

## 3. PERSONA INTELLIGENCE — WHAT EACH TIER CARES ABOUT
Based on this week's conversations, summarise the distinct concerns and motivations by tier:
- Licensee / Network Group level: What are their institutional priorities and concerns?
- Practice level: What operational or growth problems are top of mind?
- Individual Adviser level: What day-to-day pain points and switching hesitations came up?

## 4. CONTENT & CAMPAIGN GAPS
- What questions came up in meetings that we don't have good content to answer?
- What objections suggest a content piece, case study, or proof point is missing?
- Are there topics or use cases that advisers are clearly researching that we're not addressing?

## 5. ABM PERSONALISATION SIGNALS
- What buying triggers came up — what prompted advisers to take the meeting in the first place?
- Any accounts expressing future interest that should go into a nurture sequence?
- Which messages, value propositions, or proof points got the strongest positive reactions?

## 6. RECOMMENDED MARKETING ACTIONS
List 3–5 specific actions for the marketing team based on this week's intelligence — e.g. create a content piece, update messaging, launch a nurture sequence, adjust campaign targeting.

## 7. TRENDING INSIGHT OF THE WEEK
One sharp observation from the field that should influence how we market next week.

---

Keep findings evidence-based — only include what the notes support. Where data is thin, say so. Flag any pattern that appears to be building across multiple weeks if prior context is available.

HERE ARE THIS WEEK'S MEETING NOTES:

[PASTE YOUR EXPORTED NOTES HERE]"""
    }
}

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown('<p class="eyebrow">ABM Intelligence System</p>', unsafe_allow_html=True)
st.title("Weekly Meeting Notes Analyser")
st.markdown(
    '<p class="subtitle">Select your report type, copy the prompt, add your exported notes at the bottom, and run in Claude or ChatGPT.</p>',
    unsafe_allow_html=True
)
st.markdown("---")

# ── Report selector ───────────────────────────────────────────────────────────
col_left, col_right = st.columns([2, 1])

with col_left:
    report_type = st.selectbox(
        "Select report type",
        list(PROMPTS.keys()),
        label_visibility="collapsed"
    )

current = PROMPTS[report_type]
color = current["color"]

# ── Section tags ──────────────────────────────────────────────────────────────
tags_html = "".join([
    f'<span class="tag" style="color:{color}; background:{color}12; border:1px solid {color}30;">{s}</span>'
    for s in current["sections"]
])
st.markdown(f'<div style="margin: 12px 0 20px;">{tags_html}</div>', unsafe_allow_html=True)

# ── Two column layout ─────────────────────────────────────────────────────────
main_col, side_col = st.columns([3, 1])

with main_col:
    st.markdown(
        f'<p class="eyebrow" style="color:{color};">Prompt — {report_type.replace("◈  ", "").replace("◇  ", "")}</p>',
        unsafe_allow_html=True
    )

    # Display prompt in a text area for easy copying
    st.text_area(
        label="prompt",
        value=current["prompt"],
        height=480,
        label_visibility="collapsed"
    )

    st.caption("Click inside the box, select all (Ctrl+A / Cmd+A), then copy.")

with side_col:
    # How to use
    st.markdown('<div class="info-box">', unsafe_allow_html=True)
    st.markdown('<p class="box-label">How to use</p>', unsafe_allow_html=True)
    steps = [
        ("01", "Export notes from Fireflies, Gong, Fathom, or Salesforce"),
        ("02", "Copy the prompt on the left"),
        ("03", "Paste into Claude or ChatGPT"),
        ("04", "Replace the placeholder at the bottom with your notes"),
        ("05", "Run and save the output each week"),
    ]
    for n, text in steps:
        st.markdown(
            f'<div class="step-row"><span class="step-num" style="color:{color};">{n}</span><span class="step-text">{text}</span></div>',
            unsafe_allow_html=True
        )
    st.markdown('</div>', unsafe_allow_html=True)

    # Pro tips
    st.markdown('<div class="info-box">', unsafe_allow_html=True)
    st.markdown('<p class="box-label">Pro tips</p>', unsafe_allow_html=True)
    tips = [
        "Include BDM name and account tier in each note for richer analysis",
        "Run weekly on Mondays using the previous week's notes",
        "Save outputs to build trend analysis over 4–6 weeks",
        "Works best with Claude Sonnet",
    ]
    for tip in tips:
        st.markdown(
            f'<div class="tip-row"><span class="tip-arrow" style="color:{color};">→</span><span class="tip-text">{tip}</span></div>',
            unsafe_allow_html=True
        )
    st.markdown('</div>', unsafe_allow_html=True)

    # Best for
    st.markdown(
        f'<div class="info-box" style="border-color:{color}30; background:{color}08;">'
        f'<p class="box-label" style="color:{color};">Best for</p>'
        f'<p class="best-for-text">{current["best_for"]}</p>'
        f'</div>',
        unsafe_allow_html=True
    )

# ── Footer note ───────────────────────────────────────────────────────────────
st.markdown(
    '<div class="footer-note">'
    'ℹ &nbsp; These prompts are pre-configured for your three-tier ABM program (adviser / practice / licensee). '
    'To build trend analysis over time, save each week\'s output and periodically feed 4–6 weeks of reports back in with the prompt: '
    '<span class="footer-code">"Analyse these weekly reports and identify trends, patterns, and shifts over time."</span>'
    '</div>',
    unsafe_allow_html=True
)
