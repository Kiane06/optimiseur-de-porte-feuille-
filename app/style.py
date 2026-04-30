CUSTOM_CSS = """
<style>
/* ── Fonts ─────────────────────────────────── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

* {
    font-family: 'Inter', sans-serif;
}

/* ── Background & base ──────────────────────── */
.stApp {
    background-color: #F4F6FA;
    color: #1A2340;
}

section[data-testid="stSidebar"] {
    background-color: #1A2340;
    color: #FFFFFF;
}

section[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

section[data-testid="stSidebar"] .stSlider > div > div {
    background-color: #2E3F6F;
}

section[data-testid="stSidebar"] hr {
    border-color: #2E3F6F;
}

/* ── Header principal ───────────────────────── */
.app-header {
    background: linear-gradient(135deg, #1A2340 0%, #2E3F6F 100%);
    padding: 2rem 2.5rem;
    border-radius: 12px;
    margin-bottom: 1.5rem;
    color: white;
}

.app-header h1 {
    font-size: 1.8rem;
    font-weight: 700;
    margin: 0 0 0.4rem 0;
    color: white;
    letter-spacing: -0.5px;
}

.app-header p {
    font-size: 0.95rem;
    color: #A8BFDF;
    margin: 0;
    font-weight: 400;
}

/* ── Section titles ─────────────────────────── */
.section-title {
    font-size: 1.1rem;
    font-weight: 600;
    color: #1A2340;
    border-left: 4px solid #2E3F6F;
    padding-left: 0.75rem;
    margin: 1.8rem 0 1rem 0;
    letter-spacing: -0.2px;
}

/* ── Cards métriques ────────────────────────── */
.metric-card {
    background: white;
    border: 1px solid #E2E8F0;
    border-radius: 10px;
    padding: 1.2rem 1.5rem;
    text-align: center;
    box-shadow: 0 1px 4px rgba(26,35,64,0.06);
    transition: box-shadow 0.2s;
}

.metric-card:hover {
    box-shadow: 0 4px 12px rgba(26,35,64,0.12);
}

.metric-card .label {
    font-size: 0.75rem;
    font-weight: 500;
    color: #64748B;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    margin-bottom: 0.4rem;
}

.metric-card .value {
    font-size: 1.7rem;
    font-weight: 700;
    color: #1A2340;
    line-height: 1.2;
}

.metric-card .delta-pos {
    font-size: 0.8rem;
    color: #16A34A;
    font-weight: 500;
    margin-top: 0.3rem;
}

.metric-card .delta-neg {
    font-size: 0.8rem;
    color: #DC2626;
    font-weight: 500;
    margin-top: 0.3rem;
}

/* ── Portfolio cards ────────────────────────── */
.portfolio-card {
    background: white;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 1.5rem;
    box-shadow: 0 1px 4px rgba(26,35,64,0.06);
    margin-bottom: 1rem;
}

.portfolio-card-header {
    font-size: 1rem;
    font-weight: 600;
    color: #1A2340;
    margin-bottom: 0.25rem;
}

.portfolio-card-sub {
    font-size: 0.8rem;
    color: #64748B;
    margin-bottom: 1rem;
}

/* ── Theory box ─────────────────────────────── */
.theory-box {
    background: white;
    border: 1px solid #E2E8F0;
    border-left: 4px solid #2E3F6F;
    border-radius: 8px;
    padding: 1.2rem 1.5rem;
    margin-bottom: 1.5rem;
    font-size: 0.88rem;
    color: #334155;
    line-height: 1.7;
}

/* ── Dividers ───────────────────────────────── */
.section-divider {
    border: none;
    border-top: 1px solid #E2E8F0;
    margin: 2rem 0;
}

/* ── Footer ─────────────────────────────────── */
.footer {
    background: white;
    border: 1px solid #E2E8F0;
    border-radius: 10px;
    padding: 1rem 1.5rem;
    margin-top: 2.5rem;
    text-align: center;
    font-size: 0.78rem;
    color: #94A3B8;
    line-height: 1.6;
}

/* ── Streamlit overrides ────────────────────── */

/* Texte général */
.stApp, .stApp p, .stApp span, .stApp div,
.stApp label, .stApp li, .stApp h1, .stApp h2,
.stApp h3, .stApp h4 {
    color: #1A2340;
}

/* Caption */
.stApp .stCaption, .stApp small {
    color: #64748B !important;
}

div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E2E8F0;
    border-radius: 10px;
    padding: 1rem 1.2rem;
    box-shadow: 0 1px 4px rgba(26,35,64,0.05);
}

div[data-testid="stMetricLabel"] p {
    font-size: 0.75rem !important;
    color: #64748B !important;
    font-weight: 500 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.5px !important;
}

div[data-testid="stMetricValue"] {
    font-size: 1.5rem !important;
    font-weight: 700 !important;
    color: #1A2340 !important;
}

div[data-testid="stMetricDelta"] {
    color: #16A34A !important;
}

/* Expander header text */
details summary p, .streamlit-expanderHeader p {
    color: #1A2340 !important;
    font-weight: 500 !important;
}

/* Checkbox label */
.stCheckbox label p {
    color: #FFFFFF !important;
}

/* Slider label */
.stSlider label p {
    color: #FFFFFF !important;
}

/* Select slider label */
.stSelectSlider label p {
    color: #FFFFFF !important;
}

.stDataFrame {
    border: 1px solid #E2E8F0 !important;
    border-radius: 8px !important;
    overflow: hidden;
}

.stButton > button {
    background: linear-gradient(135deg, #1A2340, #2E3F6F) !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    letter-spacing: 0.3px !important;
    padding: 0.6rem 1rem !important;
    transition: opacity 0.2s !important;
}

.stButton > button:hover {
    opacity: 0.88 !important;
}

/* ── Expander ───────────────────────────────── */
.streamlit-expanderHeader {
    background: white !important;
    border: 1px solid #E2E8F0 !important;
    border-radius: 8px !important;
    font-weight: 500 !important;
    color: #1A2340 !important;
}
</style>
"""


PLOTLY_THEME = dict(
    template="plotly_white",
    paper_bgcolor="#FFFFFF",
    plot_bgcolor="#F8FAFC",
    font=dict(family="Inter, sans-serif", color="#1A2340", size=12),
    xaxis=dict(gridcolor="#E2E8F0", linecolor="#CBD5E1", tickfont=dict(size=11, color="#1A2340")),
    yaxis=dict(gridcolor="#E2E8F0", linecolor="#CBD5E1", tickfont=dict(size=11, color="#1A2340")),
    legend=dict(font=dict(color="#1A2340")),
    margin=dict(l=50, r=30, t=30, b=50),
)

# Palette cohérente pour tous les graphiques
COLORS = {
    "primary":     "#1A2340",   # bleu marine foncé
    "secondary":   "#2E3F6F",   # bleu marine clair
    "accent":      "#3B82F6",   # bleu vif
    "max_sharpe":  "#F59E0B",   # ambre
    "min_var":     "#0EA5E9",   # bleu ciel
    "equal":       "#94A3B8",   # gris
    "constrained": "#F97316",   # orange
    "positive":    "#16A34A",   # vert
    "negative":    "#DC2626",   # rouge
}