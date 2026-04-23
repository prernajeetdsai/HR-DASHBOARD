import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# ── Page Config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="HR Analytics | Employee Attrition Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Global CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Playfair+Display:wght@700&display=swap');

/* ── Root & Background ── */
html, body, [data-testid="stAppViewContainer"] {
    background: #0a0e1a !important;
    font-family: 'Inter', sans-serif;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d1117 0%, #161b27 100%) !important;
    border-right: 1px solid rgba(255,255,255,0.06);
}
[data-testid="stSidebar"] * { color: #c9d1d9 !important; }

/* ── Hero Banner ── */
.hero-banner {
    background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 40%, #0f172a 100%);
    border: 1px solid rgba(99,102,241,0.3);
    border-radius: 20px;
    padding: 50px 48px;
    margin-bottom: 36px;
    position: relative;
    overflow: hidden;
    animation: fadeSlideDown 0.8s ease-out;
}
.hero-banner::before {
    content: '';
    position: absolute;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: radial-gradient(ellipse at 50% 50%, rgba(99,102,241,0.12) 0%, transparent 60%);
    animation: pulseGlow 4s ease-in-out infinite;
}
@keyframes pulseGlow {
    0%, 100% { opacity: 0.5; transform: scale(1); }
    50% { opacity: 1; transform: scale(1.05); }
}
.hero-title {
    font-family: 'Playfair Display', serif;
    font-size: 3rem;
    font-weight: 700;
    background: linear-gradient(135deg, #c7d2fe, #818cf8, #6366f1);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0 0 8px 0;
    position: relative;
}
.hero-sub {
    font-size: 1.15rem;
    color: #94a3b8;
    font-weight: 400;
    margin: 0 0 6px 0;
    position: relative;
}
.hero-tagline {
    font-size: 0.85rem;
    color: #475569;
    font-weight: 400;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    position: relative;
}
.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(99,102,241,0.15);
    border: 1px solid rgba(99,102,241,0.4);
    border-radius: 20px;
    padding: 5px 14px;
    font-size: 0.78rem;
    color: #a5b4fc;
    font-weight: 500;
    margin-top: 16px;
    position: relative;
}

/* ── KPI Cards ── */
.kpi-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 20px;
    margin-bottom: 36px;
}
.kpi-card {
    background: linear-gradient(145deg, #1a1f2e, #1e2538);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 16px;
    padding: 28px 24px;
    position: relative;
    overflow: hidden;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    animation: fadeUp 0.6s ease-out backwards;
}
.kpi-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 20px 40px rgba(0,0,0,0.4);
}
.kpi-card::after {
    content: '';
    position: absolute;
    bottom: 0; left: 0; right: 0;
    height: 3px;
    border-radius: 0 0 16px 16px;
}
.kpi-card.red::after   { background: linear-gradient(90deg, #ef4444, #f97316); }
.kpi-card.green::after { background: linear-gradient(90deg, #10b981, #34d399); }
.kpi-card.blue::after  { background: linear-gradient(90deg, #3b82f6, #60a5fa); }
.kpi-card.purple::after{ background: linear-gradient(90deg, #8b5cf6, #a78bfa); }
.kpi-icon { font-size: 1.8rem; margin-bottom: 12px; display: block; }
.kpi-value {
    font-size: 2.4rem;
    font-weight: 800;
    color: #f1f5f9;
    line-height: 1;
    margin-bottom: 6px;
}
.kpi-label { font-size: 0.8rem; color: #64748b; text-transform: uppercase; letter-spacing: 0.12em; font-weight: 600; }
.kpi-delta {
    font-size: 0.82rem;
    font-weight: 600;
    margin-top: 8px;
    display: flex;
    align-items: center;
    gap: 4px;
}
.kpi-delta.warn { color: #f87171; }
.kpi-delta.ok   { color: #34d399; }
.kpi-delta.info { color: #60a5fa; }
.kpi-delta.note { color: #a78bfa; }

/* ── Section Headers ── */
.section-header {
    margin: 44px 0 8px 0;
    animation: fadeUp 0.5s ease-out;
}
.section-tag {
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: #6366f1;
    margin-bottom: 6px;
}
.section-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.85rem;
    color: #f1f5f9;
    font-weight: 700;
    margin: 0 0 4px 0;
}
.section-desc {
    font-size: 0.92rem;
    color: #64748b;
    font-weight: 400;
    margin: 0;
    max-width: 700px;
}

/* ── Chart Cards ── */
.chart-card {
    background: linear-gradient(145deg, #1a1f2e, #1e2538);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 18px;
    padding: 28px;
    margin-bottom: 24px;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    animation: fadeUp 0.6s ease-out backwards;
}
.chart-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 16px 40px rgba(0,0,0,0.35);
}
.chart-question {
    font-size: 1.05rem;
    font-weight: 700;
    color: #e2e8f0;
    margin: 0 0 6px 0;
    display: flex;
    align-items: center;
    gap: 10px;
}
.chart-question::before {
    content: 'Q';
    background: linear-gradient(135deg, #6366f1, #8b5cf6);
    color: white;
    width: 26px; height: 26px;
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.75rem;
    font-weight: 800;
    flex-shrink: 0;
}
.chart-insight {
    font-size: 0.85rem;
    color: #64748b;
    margin: 0 0 20px 0;
    line-height: 1.6;
    padding-left: 36px;
}
.insight-box {
    background: rgba(99,102,241,0.08);
    border: 1px solid rgba(99,102,241,0.2);
    border-left: 3px solid #6366f1;
    border-radius: 0 10px 10px 0;
    padding: 12px 16px;
    margin-top: 16px;
    font-size: 0.83rem;
    color: #94a3b8;
    line-height: 1.6;
}
.insight-box strong { color: #a5b4fc; }

/* ── Dashboard Overview Section ── */
.dashboard-header {
    background: linear-gradient(135deg, #0c1220 0%, #1a0533 50%, #0c1220 100%);
    border: 1px solid rgba(139,92,246,0.3);
    border-radius: 20px;
    padding: 44px 48px;
    margin: 44px 0 32px 0;
    text-align: center;
    position: relative;
    overflow: hidden;
}
.dashboard-header::before {
    content: '';
    position: absolute;
    inset: 0;
    background: radial-gradient(ellipse at 50% 0%, rgba(139,92,246,0.15) 0%, transparent 60%);
}
.dashboard-header-title {
    font-family: 'Playfair Display', serif;
    font-size: 2.5rem;
    font-weight: 700;
    background: linear-gradient(135deg, #ddd6fe, #a78bfa, #7c3aed);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    position: relative;
    margin: 0 0 10px 0;
}
.dashboard-header-sub {
    color: #94a3b8;
    font-size: 1rem;
    position: relative;
    margin: 0;
}

/* ── Dividers ── */
.fancy-divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(99,102,241,0.4), transparent);
    margin: 40px 0;
}

/* ── Sidebar styles ── */
.sidebar-logo {
    text-align: center;
    padding: 20px 0 30px 0;
}
.sidebar-logo-icon { font-size: 3rem; }
.sidebar-logo-text {
    font-weight: 800;
    font-size: 1.1rem;
    color: #c7d2fe !important;
    display: block;
    margin-top: 8px;
}
.sidebar-logo-sub {
    font-size: 0.72rem;
    color: #475569 !important;
    letter-spacing: 0.15em;
    text-transform: uppercase;
}
.sidebar-stat {
    background: rgba(99,102,241,0.1);
    border: 1px solid rgba(99,102,241,0.2);
    border-radius: 10px;
    padding: 10px 14px;
    margin: 6px 0;
    font-size: 0.82rem;
}

/* ── Animations ── */
@keyframes fadeSlideDown {
    from { opacity: 0; transform: translateY(-20px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes fadeUp {
    from { opacity: 0; transform: translateY(16px); }
    to   { opacity: 1; transform: translateY(0); }
}

/* ── Streamlit overrides ── */
.stPlotlyChart, [data-testid="stImage"] { border-radius: 12px !important; overflow: hidden; }
h1, h2, h3 { color: #f1f5f9 !important; }
.stMarkdown p { color: #94a3b8; }
[data-testid="metric-container"] {
    background: #1a1f2e;
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 12px;
    padding: 16px;
}
.stSelectbox label, .stRadio label, .stSlider label { color: #94a3b8 !important; font-size: 0.85rem !important; }
</style>
""", unsafe_allow_html=True)

# ── Load Data ─────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_excel("HR-Employee-Attrition.xlsx")
    df['Attrition_num'] = (df['Attrition'] == 'Yes').astype(int)
    df['AgeGroup'] = pd.cut(df['Age'], bins=[18,25,35,45,55,65],
                             labels=['18-25','26-35','36-45','46-55','56-65'])
    return df

df = load_data()

# ── Color Palette ──────────────────────────────────────────────────────────────
COLORS = {
    'primary':   '#6366f1',
    'secondary': '#8b5cf6',
    'accent':    '#ec4899',
    'yes':       '#ef4444',
    'no':        '#10b981',
    'bg':        '#1a1f2e',
    'bg2':       '#0f1118',
    'text':      '#e2e8f0',
    'muted':     '#475569',
    'grid':      '#1e2a3a',
}
PALETTE_YES_NO = [COLORS['no'], COLORS['yes']]

def style_fig(fig, title=''):
    fig.patch.set_facecolor(COLORS['bg'])
    for ax in fig.get_axes():
        ax.set_facecolor(COLORS['bg'])
        ax.tick_params(colors=COLORS['muted'], labelsize=9)
        ax.xaxis.label.set_color(COLORS['muted'])
        ax.yaxis.label.set_color(COLORS['muted'])
        ax.title.set_color(COLORS['text'])
        for spine in ax.spines.values():
            spine.set_color(COLORS['grid'])
        ax.grid(color=COLORS['grid'], linewidth=0.5, alpha=0.5)
    if title:
        fig.suptitle(title, color=COLORS['text'], fontsize=12, fontweight='600', y=1.01)
    return fig

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="sidebar-logo">
      <span class="sidebar-logo-icon">📊</span>
      <span class="sidebar-logo-text">HR Analytics</span>
      <span class="sidebar-logo-sub">Attrition Intelligence</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    page = st.radio("**Navigate**", [
        "🏠  Overview & KPIs",
        "👥  Demographics Analysis",
        "💼  Job & Role Insights",
        "😊  Satisfaction & Wellbeing",
        "💰  Compensation Analysis",
        "🧭  Dashboard — All Charts"
    ], label_visibility="collapsed")

    st.markdown("---")
    st.markdown("**🔍 Filter Data**")
    dept_filter = st.multiselect("Department", options=df['Department'].unique().tolist(),
                                  default=df['Department'].unique().tolist())
    gender_filter = st.multiselect("Gender", options=df['Gender'].unique().tolist(),
                                    default=df['Gender'].unique().tolist())

    st.markdown("---")
    st.markdown("""
    <div class="sidebar-stat">📅 Dataset: IBM HR Analytics</div>
    <div class="sidebar-stat">👤 1,470 Employees</div>
    <div class="sidebar-stat">📋 35 Features</div>
    <div class="sidebar-stat">⚠️ 16.1% Attrition Rate</div>
    """, unsafe_allow_html=True)

# Apply filters
dff = df[df['Department'].isin(dept_filter) & df['Gender'].isin(gender_filter)]

# ── Page: Overview ────────────────────────────────────────────────────────────
if "Overview" in page:
    st.markdown("""
    <div class="hero-banner">
      <div class="hero-title">HR Attrition Intelligence Hub</div>
      <div class="hero-sub">Strategic workforce analytics for senior leadership & HR decision-makers</div>
      <div class="hero-tagline">IBM HR Analytics Dataset · 1,470 Employees · 35 Dimensions</div>
      <div class="hero-badge">🔴 Live Analytics &nbsp;|&nbsp; 📊 15 Interactive Visualizations &nbsp;|&nbsp; 🤖 AI-Powered Insights</div>
    </div>
    """, unsafe_allow_html=True)

    # KPI Cards
    total = len(dff)
    left  = dff['Attrition_num'].sum()
    stayed = total - left
    rate  = round(left / total * 100, 1) if total else 0
    avg_income = round(dff['MonthlyIncome'].mean(), 0)
    avg_tenure = round(dff['YearsAtCompany'].mean(), 1)
    ot_pct = round((dff['OverTime']=='Yes').mean()*100, 1)

    st.markdown(f"""
    <div class="kpi-grid">
      <div class="kpi-card red" style="animation-delay:0.0s">
        <span class="kpi-icon">⚠️</span>
        <div class="kpi-value">{rate}%</div>
        <div class="kpi-label">Attrition Rate</div>
        <div class="kpi-delta warn">▲ {left} employees left</div>
      </div>
      <div class="kpi-card green" style="animation-delay:0.1s">
        <span class="kpi-icon">✅</span>
        <div class="kpi-value">{stayed:,}</div>
        <div class="kpi-label">Employees Retained</div>
        <div class="kpi-delta ok">● {round(stayed/total*100,1)}% retention rate</div>
      </div>
      <div class="kpi-card blue" style="animation-delay:0.2s">
        <span class="kpi-icon">💵</span>
        <div class="kpi-value">${avg_income:,.0f}</div>
        <div class="kpi-label">Avg Monthly Income</div>
        <div class="kpi-delta info">● Across all employees</div>
      </div>
      <div class="kpi-card purple" style="animation-delay:0.3s">
        <span class="kpi-icon">🕐</span>
        <div class="kpi-value">{avg_tenure} yrs</div>
        <div class="kpi-label">Avg Tenure</div>
        <div class="kpi-delta note">● {ot_pct}% work overtime</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)

    # Chart 1 – Attrition Split
    col1, col2 = st.columns([1,1])
    with col1:
        st.markdown("""
        <div class="chart-card">
          <div class="chart-question">What is the overall attrition split across the workforce?</div>
          <div class="chart-insight">A fundamental view of how many employees stayed versus left — the baseline for all downstream analysis.</div>
        </div>
        """, unsafe_allow_html=True)
        fig, ax = plt.subplots(figsize=(6,4))
        style_fig(fig)
        counts = dff['Attrition'].value_counts()
        wedge_props = {'linewidth': 3, 'edgecolor': COLORS['bg']}
        patches, texts, autotexts = ax.pie(
            counts, labels=['Stayed','Left'],
            colors=[COLORS['no'], COLORS['yes']],
            autopct='%1.1f%%', startangle=90,
            wedgeprops=wedge_props,
            pctdistance=0.75,
            explode=[0, 0.06]
        )
        for t in texts: t.set_color(COLORS['text']); t.set_fontsize(11); t.set_fontweight('600')
        for at in autotexts: at.set_color('white'); at.set_fontsize(10); at.set_fontweight('700')
        centre = plt.Circle((0,0), 0.5, fc=COLORS['bg'])
        ax.add_patch(centre)
        ax.text(0, 0, f"{rate}%\nAttrition", ha='center', va='center',
                color=COLORS['yes'], fontsize=13, fontweight='800')
        ax.set_title("Overall Attrition Distribution", color=COLORS['text'], fontsize=11, pad=12)
        st.pyplot(fig, use_container_width=True)
        plt.close()
        st.markdown(f"""
        <div class="insight-box">
          💡 <strong>{left} out of {total}</strong> employees left the company, yielding a <strong>{rate}% attrition rate</strong> — 
          significantly above the typical industry benchmark of 10–12%, signalling urgent retention intervention is needed.
        </div>""", unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="chart-card">
          <div class="chart-question">Which department has the highest attrition rate?</div>
          <div class="chart-insight">Departmental breakdown reveals where talent leakage is most concentrated, enabling targeted HR interventions.</div>
        </div>
        """, unsafe_allow_html=True)
        dept_data = dff.groupby('Department')['Attrition_num'].agg(['sum','count']).reset_index()
        dept_data['rate'] = dept_data['sum'] / dept_data['count'] * 100
        dept_data = dept_data.sort_values('rate', ascending=True)

        fig, ax = plt.subplots(figsize=(6,4))
        style_fig(fig)
        bars = ax.barh(dept_data['Department'], dept_data['rate'],
                       color=[COLORS['yes'] if r > 16 else COLORS['primary'] for r in dept_data['rate']],
                       height=0.5, edgecolor='none')
        for bar, val in zip(bars, dept_data['rate']):
            ax.text(val + 0.3, bar.get_y() + bar.get_height()/2,
                    f"{val:.1f}%", va='center', color=COLORS['text'], fontsize=10, fontweight='700')
        ax.axvline(x=16.1, color=COLORS['accent'], linestyle='--', linewidth=1.5, alpha=0.7, label='Avg 16.1%')
        ax.legend(facecolor=COLORS['bg'], edgecolor=COLORS['grid'], labelcolor=COLORS['muted'], fontsize=9)
        ax.set_xlabel("Attrition Rate (%)", color=COLORS['muted'])
        ax.set_title("Attrition Rate by Department", color=COLORS['text'], fontsize=11)
        ax.set_xlim(0, 28)
        for t in ax.get_yticklabels(): t.set_color(COLORS['text']); t.set_fontsize(9)
        st.pyplot(fig, use_container_width=True)
        plt.close()
        st.markdown("""
        <div class="insight-box">
          💡 <strong>Sales (20.6%)</strong> leads attrition, followed by <strong>HR (19.0%)</strong>. 
          Research & Development at 13.8% is below average — suggesting stronger engagement or clearer career paths in technical roles.
        </div>""", unsafe_allow_html=True)

    st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)

    # Chart – OverTime impact
    st.markdown("""
    <div class="chart-card">
      <div class="chart-question">How strongly does overtime work predict employee departure?</div>
      <div class="chart-insight">Overtime is one of the most controllable levers for HR — this chart quantifies its exact impact on attrition.</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([3,2])
    with col1:
        ot_data = dff.groupby(['OverTime','Attrition']).size().unstack(fill_value=0)
        ot_data['Total'] = ot_data.sum(axis=1)
        ot_data['YesPct'] = ot_data['Yes']/ot_data['Total']*100

        fig, axes = plt.subplots(1,2, figsize=(9,4))
        style_fig(fig)
        # Stacked bar
        ax = axes[0]
        ot_pcts_no  = (ot_data['No'] /ot_data['Total']*100).values
        ot_pcts_yes = (ot_data['Yes']/ot_data['Total']*100).values
        x = np.arange(len(ot_data))
        b1 = ax.bar(x, ot_pcts_no,  color=COLORS['no'],  label='Stayed', edgecolor='none')
        b2 = ax.bar(x, ot_pcts_yes, bottom=ot_pcts_no,   color=COLORS['yes'], label='Left', edgecolor='none')
        ax.set_xticks(x); ax.set_xticklabels(['No OT','Yes OT'], color=COLORS['text'], fontsize=10)
        ax.set_ylabel("Percentage (%)", color=COLORS['muted'])
        ax.set_title("OT vs Attrition (Stacked)", color=COLORS['text'], fontsize=10)
        ax.legend(facecolor=COLORS['bg'], edgecolor=COLORS['grid'], labelcolor=COLORS['muted'], fontsize=8)
        for bar, val in zip(b2, ot_pcts_yes):
            ax.text(bar.get_x()+bar.get_width()/2, bar.get_y()+bar.get_height()/2,
                    f"{val:.0f}%", ha='center', va='center', color='white', fontsize=11, fontweight='800')
        # Rate bar
        ax2 = axes[1]
        colors_ot = [COLORS['no'] if v < 20 else COLORS['yes'] for v in ot_data['YesPct']]
        bars = ax2.bar(['No OT','Yes OT'], ot_data['YesPct'], color=colors_ot, edgecolor='none', width=0.5)
        for bar, val in zip(bars, ot_data['YesPct']):
            ax2.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.5,
                     f"{val:.1f}%", ha='center', color=COLORS['text'], fontsize=12, fontweight='800')
        ax2.set_ylabel("Attrition Rate (%)", color=COLORS['muted'])
        ax2.set_title("Attrition Rate Comparison", color=COLORS['text'], fontsize=10)
        ax2.set_ylim(0, 55)
        for t in ax2.get_xticklabels(): t.set_color(COLORS['text']); t.set_fontsize(10)
        st.pyplot(fig, use_container_width=True)
        plt.close()
    with col2:
        ot_yes_rate = dff[dff['OverTime']=='Yes']['Attrition_num'].mean()*100
        ot_no_rate  = dff[dff['OverTime']=='No']['Attrition_num'].mean()*100
        st.markdown(f"""
        <div class="insight-box" style="margin-top:40px">
          💡 Employees who work <strong>overtime have a {ot_yes_rate:.1f}% attrition rate</strong> — 
          nearly <strong>{ot_yes_rate/ot_no_rate:.1f}x higher</strong> than those who don't ({ot_no_rate:.1f}%). 
          This is one of the single strongest predictors of attrition in the dataset. 
          Reviewing overtime policies could immediately reduce churn.
        </div>""", unsafe_allow_html=True)


# ── Page: Demographics ────────────────────────────────────────────────────────
elif "Demographics" in page:
    st.markdown("""
    <div class="section-header">
      <div class="section-tag">02 · Demographics</div>
      <div class="section-title">Who Is Leaving? — People Profiling</div>
      <div class="section-desc">Understanding the demographic profile of departing employees helps craft targeted retention policies for specific cohorts.</div>
    </div>
    """, unsafe_allow_html=True)

    # Age distribution
    st.markdown("""
    <div class="chart-card">
      <div class="chart-question">Which age group has the highest risk of leaving the organization?</div>
      <div class="chart-insight">Age-based attrition patterns reveal whether early-career burnout, mid-career stagnation, or late-career transition is the primary driver of departures.</div>
    </div>
    """, unsafe_allow_html=True)

    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    style_fig(fig)
    age_att = dff.groupby(['AgeGroup', 'Attrition'], observed=True).size().unstack(fill_value=0)
    age_rate = (dff.groupby('AgeGroup', observed=True)['Attrition_num'].mean() * 100)

    ax = axes[0]
    x = np.arange(len(age_att))
    w = 0.35
    b1 = ax.bar(x - w/2, age_att['No'],  width=w, color=COLORS['no'],  label='Stayed', edgecolor='none', alpha=0.9)
    b2 = ax.bar(x + w/2, age_att['Yes'], width=w, color=COLORS['yes'], label='Left',   edgecolor='none', alpha=0.9)
    ax.set_xticks(x); ax.set_xticklabels(age_att.index, color=COLORS['text'], fontsize=9)
    ax.set_ylabel("Employee Count", color=COLORS['muted'])
    ax.set_title("Attrition by Age Group (Count)", color=COLORS['text'], fontsize=11)
    ax.legend(facecolor=COLORS['bg'], edgecolor=COLORS['grid'], labelcolor=COLORS['muted'])

    ax2 = axes[1]
    bar_colors = [COLORS['yes'] if r > 20 else COLORS['primary'] for r in age_rate]
    bars = ax2.bar(age_rate.index, age_rate.values, color=bar_colors, edgecolor='none', alpha=0.9)
    ax2.axhline(y=dff['Attrition_num'].mean()*100, color=COLORS['accent'], linestyle='--',
                linewidth=1.5, label='Overall avg', alpha=0.8)
    for bar, val in zip(bars, age_rate.values):
        ax2.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.5,
                 f"{val:.1f}%", ha='center', color=COLORS['text'], fontsize=10, fontweight='700')
    ax2.set_ylabel("Attrition Rate (%)", color=COLORS['muted'])
    ax2.set_title("Attrition Rate by Age Group", color=COLORS['text'], fontsize=11)
    ax2.legend(facecolor=COLORS['bg'], edgecolor=COLORS['grid'], labelcolor=COLORS['muted'])
    for t in ax2.get_xticklabels(): t.set_color(COLORS['text']); t.set_fontsize(9)
    st.pyplot(fig, use_container_width=True)
    plt.close()
    st.markdown("""
    <div class="insight-box">
      💡 The <strong>18-25 age group has the highest attrition at 34.8%</strong> — more than double the company average. 
      This "entry-level exodus" often reflects unmet expectations, lack of mentorship, or below-market compensation. 
      Structured onboarding and early career development programs could significantly reduce this cohort's churn.
    </div>""", unsafe_allow_html=True)

    st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="chart-card">
          <div class="chart-question">Does gender play a role in attrition patterns?</div>
          <div class="chart-insight">Gender-disaggregated data can surface equity issues in retention — e.g., promotion gaps or work-life balance disparities by gender.</div>
        </div>
        """, unsafe_allow_html=True)
        gen_data = dff.groupby(['Gender','Attrition']).size().unstack(fill_value=0)
        gen_rate = dff.groupby('Gender')['Attrition_num'].mean() * 100

        fig, ax = plt.subplots(figsize=(6,4))
        style_fig(fig)
        x = np.arange(len(gen_data)); w = 0.35
        ax.bar(x-w/2, gen_data['No'],  width=w, color=COLORS['no'],  label='Stayed', edgecolor='none', alpha=0.9)
        ax.bar(x+w/2, gen_data['Yes'], width=w, color=COLORS['yes'], label='Left',   edgecolor='none', alpha=0.9)
        for i, (g, r) in enumerate(gen_rate.items()):
            ax.text(i+w/2, gen_data.loc[g,'Yes']+5, f"{r:.1f}%", ha='center',
                    color=COLORS['yes'], fontsize=10, fontweight='800')
        ax.set_xticks(x); ax.set_xticklabels(gen_data.index, color=COLORS['text'])
        ax.set_title("Attrition by Gender", color=COLORS['text'], fontsize=11)
        ax.legend(facecolor=COLORS['bg'], edgecolor=COLORS['grid'], labelcolor=COLORS['muted'])
        st.pyplot(fig, use_container_width=True); plt.close()
        st.markdown("""
        <div class="insight-box">
          💡 <strong>Male attrition (17.0%)</strong> is slightly higher than <strong>female (14.8%)</strong>. 
          The gap is not dramatic but warrants monitoring — particularly for roles where gender imbalance already exists.
        </div>""", unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="chart-card">
          <div class="chart-question">How does marital status relate to attrition risk?</div>
          <div class="chart-insight">Life stage and personal obligations can heavily influence an employee's propensity to stay or leave.</div>
        </div>
        """, unsafe_allow_html=True)
        mar_data = dff.groupby(['MaritalStatus','Attrition']).size().unstack(fill_value=0)
        mar_rate = dff.groupby('MaritalStatus')['Attrition_num'].mean() * 100
        mar_data = mar_data.reindex(mar_rate.sort_values(ascending=False).index)

        fig, ax = plt.subplots(figsize=(6,4))
        style_fig(fig)
        bar_colors_m = [COLORS['yes'] if r > 20 else COLORS['primary'] for r in mar_rate[mar_data.index]]
        bars = ax.bar(mar_data.index, [mar_rate[i] for i in mar_data.index],
                      color=bar_colors_m, edgecolor='none', alpha=0.9, width=0.5)
        for bar, val in zip(bars, [mar_rate[i] for i in mar_data.index]):
            ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.3,
                    f"{val:.1f}%", ha='center', color=COLORS['text'], fontsize=12, fontweight='800')
        ax.set_ylabel("Attrition Rate (%)", color=COLORS['muted'])
        ax.set_title("Attrition Rate by Marital Status", color=COLORS['text'], fontsize=11)
        for t in ax.get_xticklabels(): t.set_color(COLORS['text'])
        st.pyplot(fig, use_container_width=True); plt.close()
        st.markdown("""
        <div class="insight-box">
          💡 <strong>Single employees have a 25.5% attrition rate</strong> — significantly higher than Divorced (10.1%) or Married (12.5%). 
          Single workers are more mobile and have fewer financial/family anchors keeping them at the company.
        </div>""", unsafe_allow_html=True)

    st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)

    # Business Travel
    st.markdown("""
    <div class="chart-card">
      <div class="chart-question">Does frequent business travel accelerate employee burnout and attrition?</div>
      <div class="chart-insight">Travel intensity directly affects work-life balance. Understanding its attrition link helps set sustainable travel policies.</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([2,1])
    with col1:
        bt_data = dff.groupby('BusinessTravel')['Attrition_num'].agg(['sum','count']).reset_index()
        bt_data['rate'] = bt_data['sum'] / bt_data['count'] * 100
        bt_data = bt_data.sort_values('rate', ascending=False)
        bt_data['label'] = bt_data['BusinessTravel'].str.replace('Travel_','').str.replace('Non-Travel','No Travel')

        fig, ax = plt.subplots(figsize=(8,3.5))
        style_fig(fig)
        bar_colors_bt = [COLORS['yes'] if r > 16 else COLORS['primary'] for r in bt_data['rate']]
        bars = ax.barh(bt_data['label'], bt_data['rate'], color=bar_colors_bt, height=0.45, edgecolor='none', alpha=0.9)
        for bar, val in zip(bars, bt_data['rate']):
            ax.text(val + 0.3, bar.get_y()+bar.get_height()/2,
                    f"{val:.1f}%", va='center', color=COLORS['text'], fontsize=11, fontweight='800')
        ax.axvline(x=dff['Attrition_num'].mean()*100, color=COLORS['accent'], linestyle='--',
                   linewidth=1.5, label='Company avg', alpha=0.8)
        ax.legend(facecolor=COLORS['bg'], edgecolor=COLORS['grid'], labelcolor=COLORS['muted'])
        ax.set_xlabel("Attrition Rate (%)", color=COLORS['muted'])
        ax.set_title("Attrition Rate by Business Travel Frequency", color=COLORS['text'], fontsize=11)
        ax.set_xlim(0, 32)
        for t in ax.get_yticklabels(): t.set_color(COLORS['text'])
        st.pyplot(fig, use_container_width=True); plt.close()
    with col2:
        st.markdown("""
        <div class="insight-box" style="margin-top:40px">
          💡 <strong>Frequent travelers have nearly 3× the attrition rate (24.9%)</strong> of non-travelers (8.0%). 
          Consider virtual meeting policies, travel caps, and additional PTO for high-travel employees.
        </div>""", unsafe_allow_html=True)


# ── Page: Job & Role Insights ─────────────────────────────────────────────────
elif "Job" in page:
    st.markdown("""
    <div class="section-header">
      <div class="section-tag">03 · Job & Role</div>
      <div class="section-title">Role-Level Attrition Patterns</div>
      <div class="section-desc">Drilling into specific job roles and levels reveals structural retention problems that require targeted career-path interventions.</div>
    </div>
    """, unsafe_allow_html=True)

    # Job role
    st.markdown("""
    <div class="chart-card">
      <div class="chart-question">Which job roles have dangerously high attrition rates demanding immediate HR action?</div>
      <div class="chart-insight">Not all roles are equal — identifying the top-risk roles is the first step to allocating retention budgets effectively.</div>
    </div>
    """, unsafe_allow_html=True)

    role_data = dff.groupby('JobRole')['Attrition_num'].agg(['sum','count']).reset_index()
    role_data['rate'] = role_data['sum'] / role_data['count'] * 100
    role_data = role_data.sort_values('rate', ascending=True)

    fig, ax = plt.subplots(figsize=(12,5))
    style_fig(fig)
    bar_colors_r = [COLORS['yes'] if r > 20 else (COLORS['accent'] if r > 15 else COLORS['primary'])
                    for r in role_data['rate']]
    bars = ax.barh(role_data['JobRole'], role_data['rate'],
                   color=bar_colors_r, height=0.55, edgecolor='none', alpha=0.92)
    for bar, (_, row) in zip(bars, role_data.iterrows()):
        ax.text(row['rate'] + 0.3, bar.get_y()+bar.get_height()/2,
                f"{row['rate']:.1f}%  ({row['sum']}/{row['count']})",
                va='center', color=COLORS['text'], fontsize=9.5, fontweight='600')
    ax.axvline(x=dff['Attrition_num'].mean()*100, color=COLORS['accent'],
               linestyle='--', linewidth=1.5, label=f"Avg {dff['Attrition_num'].mean()*100:.1f}%", alpha=0.8)
    ax.legend(facecolor=COLORS['bg'], edgecolor=COLORS['grid'], labelcolor=COLORS['muted'])
    ax.set_xlabel("Attrition Rate (%)", color=COLORS['muted'])
    ax.set_title("Attrition Rate by Job Role", color=COLORS['text'], fontsize=12, pad=10)
    ax.set_xlim(0, 50)
    for t in ax.get_yticklabels(): t.set_color(COLORS['text']); t.set_fontsize(9.5)
    st.pyplot(fig, use_container_width=True); plt.close()
    st.markdown("""
    <div class="insight-box">
      💡 <strong>Sales Representatives lead at 39.8%</strong> — nearly 1 in 2.5 leave. <strong>Laboratory Technicians (23.9%)</strong> and 
      <strong>Human Resources (23.1%)</strong> are also critical. Meanwhile, <strong>Research Directors (2.5%)</strong> and 
      <strong>Managers (4.9%)</strong> show strong stability, likely due to seniority, compensation, and influence.
    </div>""", unsafe_allow_html=True)

    st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="chart-card">
          <div class="chart-question">Are junior employees more likely to quit than senior ones?</div>
          <div class="chart-insight">Job level is a proxy for career progression — understanding attrition by level reveals whether career ladders are functioning.</div>
        </div>
        """, unsafe_allow_html=True)
        jl_rate = dff.groupby('JobLevel')['Attrition_num'].mean()*100
        jl_count = dff.groupby('JobLevel')['Attrition_num'].count()

        fig, ax = plt.subplots(figsize=(6,4))
        style_fig(fig)
        bar_colors_jl = [COLORS['yes'] if r > 20 else COLORS['primary'] for r in jl_rate]
        bars = ax.bar([f"L{i}" for i in jl_rate.index], jl_rate.values,
                      color=bar_colors_jl, edgecolor='none', alpha=0.9, width=0.6)
        for bar, (val, cnt) in zip(bars, zip(jl_rate.values, jl_count.values)):
            ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.5,
                    f"{val:.0f}%\nn={cnt}", ha='center', color=COLORS['text'], fontsize=9, fontweight='700')
        ax.set_xlabel("Job Level (L1=Junior → L5=Executive)", color=COLORS['muted'], fontsize=9)
        ax.set_ylabel("Attrition Rate (%)", color=COLORS['muted'])
        ax.set_title("Attrition Rate by Job Level", color=COLORS['text'], fontsize=11)
        for t in ax.get_xticklabels(): t.set_color(COLORS['text'])
        st.pyplot(fig, use_container_width=True); plt.close()
        st.markdown("""
        <div class="insight-box">
          💡 <strong>Level 1 employees churn at 26.3%</strong> while Level 5 executives are near 0%. 
          Junior employees face the least career security, lowest pay, and highest workload pressure — a perfect storm for departure.
        </div>""", unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="chart-card">
          <div class="chart-question">Does having stock options make employees stay longer?</div>
          <div class="chart-insight">Equity compensation aligns employee interests with company success — measuring its impact on retention quantifies its ROI.</div>
        </div>
        """, unsafe_allow_html=True)
        stock_rate = dff.groupby('StockOptionLevel')['Attrition_num'].mean()*100

        fig, ax = plt.subplots(figsize=(6,4))
        style_fig(fig)
        bar_colors_s = [COLORS['yes'] if r > 16 else COLORS['no'] for r in stock_rate]
        bars = ax.bar([f"Level {i}" for i in stock_rate.index], stock_rate.values,
                      color=bar_colors_s, edgecolor='none', alpha=0.9, width=0.6)
        for bar, val in zip(bars, stock_rate.values):
            ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.4,
                    f"{val:.1f}%", ha='center', color=COLORS['text'], fontsize=12, fontweight='800')
        ax.set_xlabel("Stock Option Level (0=None → 3=High)", color=COLORS['muted'], fontsize=9)
        ax.set_ylabel("Attrition Rate (%)", color=COLORS['muted'])
        ax.set_title("Attrition Rate by Stock Option Level", color=COLORS['text'], fontsize=11)
        for t in ax.get_xticklabels(): t.set_color(COLORS['text']); t.set_fontsize(9)
        st.pyplot(fig, use_container_width=True); plt.close()
        st.markdown("""
        <div class="insight-box">
          💡 Employees with <strong>no stock options have 24.4% attrition</strong> vs only <strong>7.6% for Level 2 holders</strong>. 
          Extending stock option plans — especially to high-risk roles — is a cost-effective retention tool.
        </div>""", unsafe_allow_html=True)

    st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)

    # Education field
    st.markdown("""
    <div class="chart-card">
      <div class="chart-question">Does educational background predict likelihood of leaving?</div>
      <div class="chart-insight">Some fields have stronger external job markets, making those employees easier to poach and harder to retain.</div>
    </div>
    """, unsafe_allow_html=True)

    edu_rate = dff.groupby('EducationField')['Attrition_num'].mean()*100
    edu_rate = edu_rate.sort_values(ascending=False)

    fig, ax = plt.subplots(figsize=(11,3.5))
    style_fig(fig)
    bar_colors_e = [COLORS['yes'] if r > 18 else (COLORS['accent'] if r > 14 else COLORS['primary'])
                    for r in edu_rate]
    bars = ax.bar(edu_rate.index, edu_rate.values, color=bar_colors_e, edgecolor='none', alpha=0.9, width=0.55)
    for bar, val in zip(bars, edu_rate.values):
        ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.3,
                f"{val:.1f}%", ha='center', color=COLORS['text'], fontsize=10, fontweight='700')
    ax.axhline(y=dff['Attrition_num'].mean()*100, color=COLORS['accent'],
               linestyle='--', linewidth=1.5, label='Avg', alpha=0.8)
    ax.legend(facecolor=COLORS['bg'], edgecolor=COLORS['grid'], labelcolor=COLORS['muted'])
    ax.set_ylabel("Attrition Rate (%)", color=COLORS['muted'])
    ax.set_title("Attrition Rate by Education Field", color=COLORS['text'], fontsize=11)
    for t in ax.get_xticklabels(): t.set_color(COLORS['text']); t.set_fontsize(9)
    st.pyplot(fig, use_container_width=True); plt.close()
    st.markdown("""
    <div class="insight-box">
      💡 <strong>Human Resources (25.9%)</strong> and <strong>Technical Degree (24.2%)</strong> backgrounds have the highest attrition. 
      HR professionals are often under-compensated and undervalued, while technical degree holders are heavily recruited by the market.
    </div>""", unsafe_allow_html=True)


# ── Page: Satisfaction & Wellbeing ────────────────────────────────────────────
elif "Satisfaction" in page:
    st.markdown("""
    <div class="section-header">
      <div class="section-tag">04 · Satisfaction & Wellbeing</div>
      <div class="section-title">Employee Experience — The Root Causes</div>
      <div class="section-desc">Satisfaction metrics are the leading indicators of attrition. Understanding what drives disengagement is key to preventive action.</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="chart-card">
          <div class="chart-question">How does job satisfaction level correlate with the decision to leave?</div>
          <div class="chart-insight">Job satisfaction is a lagging indicator — but its correlation with attrition validates the importance of engagement surveys.</div>
        </div>
        """, unsafe_allow_html=True)
        js_rate = dff.groupby('JobSatisfaction')['Attrition_num'].mean()*100
        js_labels = {1:'Very Low\n(1)', 2:'Low\n(2)', 3:'Medium\n(3)', 4:'High\n(4)'}

        fig, ax = plt.subplots(figsize=(6,4))
        style_fig(fig)
        grad_colors = ['#ef4444','#f97316','#eab308','#10b981']
        bars = ax.bar([js_labels[i] for i in js_rate.index], js_rate.values,
                      color=grad_colors, edgecolor='none', alpha=0.92, width=0.55)
        for bar, val in zip(bars, js_rate.values):
            ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.4,
                    f"{val:.1f}%", ha='center', color=COLORS['text'], fontsize=12, fontweight='800')
        ax.set_ylabel("Attrition Rate (%)", color=COLORS['muted'])
        ax.set_title("Attrition Rate by Job Satisfaction", color=COLORS['text'], fontsize=11)
        for t in ax.get_xticklabels(): t.set_color(COLORS['text']); t.set_fontsize(8)
        st.pyplot(fig, use_container_width=True); plt.close()
        st.markdown("""
        <div class="insight-box">
          💡 <strong>Unsatisfied employees (Level 1) churn at 22.8%</strong> vs <strong>11.3% for highly satisfied ones (Level 4)</strong> — 
          a 2× difference. Annual pulse surveys and proactive manager check-ins can catch disengagement early.
        </div>""", unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="chart-card">
          <div class="chart-question">Does a poor work-life balance drive employees to resign?</div>
          <div class="chart-insight">Work-life balance is increasingly a primary job selection criterion — organizations failing here pay a retention premium.</div>
        </div>
        """, unsafe_allow_html=True)
        wlb_rate = dff.groupby('WorkLifeBalance')['Attrition_num'].mean()*100
        wlb_labels = {1:'Bad\n(1)', 2:'Good\n(2)', 3:'Better\n(3)', 4:'Best\n(4)'}

        fig, ax = plt.subplots(figsize=(6,4))
        style_fig(fig)
        wlb_colors = ['#ef4444','#f97316','#10b981','#3b82f6']
        bars = ax.bar([wlb_labels[i] for i in wlb_rate.index], wlb_rate.values,
                      color=wlb_colors, edgecolor='none', alpha=0.92, width=0.55)
        for bar, val in zip(bars, wlb_rate.values):
            ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.4,
                    f"{val:.1f}%", ha='center', color=COLORS['text'], fontsize=12, fontweight='800')
        ax.set_ylabel("Attrition Rate (%)", color=COLORS['muted'])
        ax.set_title("Attrition Rate by Work-Life Balance", color=COLORS['text'], fontsize=11)
        for t in ax.get_xticklabels(): t.set_color(COLORS['text']); t.set_fontsize(8)
        st.pyplot(fig, use_container_width=True); plt.close()
        st.markdown("""
        <div class="insight-box">
          💡 <strong>"Bad" work-life balance leads to 31.2% attrition</strong> — the highest in this category. 
          Interestingly, "Best" WLB (17.6%) is slightly above "Better" (14.2%), possibly reflecting overconfidence in very senior roles.
        </div>""", unsafe_allow_html=True)

    st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="chart-card">
          <div class="chart-question">How does the physical work environment affect employee retention?</div>
          <div class="chart-insight">Environment satisfaction encompasses workspace quality, facilities, and team culture — all within direct management control.</div>
        </div>
        """, unsafe_allow_html=True)
        env_rate = dff.groupby('EnvironmentSatisfaction')['Attrition_num'].mean()*100
        env_labels = {1:'Low (1)', 2:'Medium (2)', 3:'High (3)', 4:'Very High (4)'}

        fig, ax = plt.subplots(figsize=(6,4))
        style_fig(fig)
        env_colors = ['#ef4444','#f97316','#10b981','#22d3ee']
        bars = ax.bar([env_labels[i] for i in env_rate.index], env_rate.values,
                      color=env_colors, edgecolor='none', alpha=0.9, width=0.55)
        for bar, val in zip(bars, env_rate.values):
            ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.4,
                    f"{val:.1f}%", ha='center', color=COLORS['text'], fontsize=11, fontweight='800')
        ax.set_ylabel("Attrition Rate (%)", color=COLORS['muted'])
        ax.set_title("Attrition by Environment Satisfaction", color=COLORS['text'], fontsize=11)
        for t in ax.get_xticklabels(): t.set_color(COLORS['text']); t.set_fontsize(8)
        st.pyplot(fig, use_container_width=True); plt.close()
        st.markdown("""
        <div class="insight-box">
          💡 <strong>Low environment satisfaction = 25.4% attrition</strong> vs 13.5% for very high. 
          Investments in modern workspaces, ergonomics, and culture have measurable ROI in retention.
        </div>""", unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="chart-card">
          <div class="chart-question">Does longer distance from home predict resignation?</div>
          <div class="chart-insight">Commute burden adds invisible stress that compounds over time — it's a silent attrition driver that remote-work policies can address.</div>
        </div>
        """, unsafe_allow_html=True)
        dist_bins = pd.cut(dff['DistanceFromHome'], bins=[0,5,10,15,20,30],
                           labels=['0-5 km','6-10 km','11-15 km','16-20 km','21+ km'])
        dist_rate = dff.groupby(dist_bins, observed=True)['Attrition_num'].mean()*100

        fig, ax = plt.subplots(figsize=(6,4))
        style_fig(fig)
        bar_colors_d = [COLORS['no'] if r < 16 else COLORS['yes'] for r in dist_rate]
        bars = ax.bar(dist_rate.index, dist_rate.values, color=bar_colors_d, edgecolor='none', alpha=0.9, width=0.6)
        for bar, val in zip(bars, dist_rate.values):
            ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.4,
                    f"{val:.1f}%", ha='center', color=COLORS['text'], fontsize=10, fontweight='700')
        ax.set_ylabel("Attrition Rate (%)", color=COLORS['muted'])
        ax.set_title("Attrition by Distance from Home", color=COLORS['text'], fontsize=11)
        for t in ax.get_xticklabels(): t.set_color(COLORS['text']); t.set_fontsize(9)
        st.pyplot(fig, use_container_width=True); plt.close()
        st.markdown("""
        <div class="insight-box">
          💡 Employees living <strong>21+ km away have higher attrition</strong>. Remote/hybrid flexibility for far-commuters 
          could be a cost-effective retention benefit — especially post-pandemic when expectations have shifted.
        </div>""", unsafe_allow_html=True)

    st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)

    # Years at company / promotion
    st.markdown("""
    <div class="chart-card">
      <div class="chart-question">Do employees who haven't been promoted recently show higher attrition rates?</div>
      <div class="chart-insight">Career stagnation is a key driver of disengagement. The time since last promotion reveals whether career paths are perceived as blocked.</div>
    </div>
    """, unsafe_allow_html=True)

    prom_bins = pd.cut(dff['YearsSinceLastPromotion'], bins=[-1,0,1,2,5,15],
                       labels=['<1 yr','1 yr','2 yrs','3-5 yrs','6+ yrs'])
    prom_rate = dff.groupby(prom_bins, observed=True)['Attrition_num'].mean()*100

    col1, col2 = st.columns([2,1])
    with col1:
        fig, ax = plt.subplots(figsize=(9,3.5))
        style_fig(fig)
        bar_colors_p = [COLORS['yes'] if r > 16 else COLORS['primary'] for r in prom_rate]
        bars = ax.bar(prom_rate.index, prom_rate.values, color=bar_colors_p, edgecolor='none', alpha=0.9, width=0.55)
        for bar, val in zip(bars, prom_rate.values):
            ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.4,
                    f"{val:.1f}%", ha='center', color=COLORS['text'], fontsize=11, fontweight='800')
        ax.axhline(y=dff['Attrition_num'].mean()*100, color=COLORS['accent'],
                   linestyle='--', linewidth=1.5, label='Avg', alpha=0.8)
        ax.legend(facecolor=COLORS['bg'], edgecolor=COLORS['grid'], labelcolor=COLORS['muted'])
        ax.set_ylabel("Attrition Rate (%)", color=COLORS['muted'])
        ax.set_title("Attrition vs Years Since Last Promotion", color=COLORS['text'], fontsize=11)
        for t in ax.get_xticklabels(): t.set_color(COLORS['text'])
        st.pyplot(fig, use_container_width=True); plt.close()
    with col2:
        st.markdown("""
        <div class="insight-box" style="margin-top:32px">
          💡 Recent promotions (<1 yr) show <strong>elevated churn (17.7%)</strong> — possibly reflecting 
          promoted employees receiving outside competing offers. The <strong>3-5 year stagnation window is also a risk zone</strong>. 
          Clear promotion timelines and transparent criteria are essential.
        </div>""", unsafe_allow_html=True)


# ── Page: Compensation ────────────────────────────────────────────────────────
elif "Compensation" in page:
    st.markdown("""
    <div class="section-header">
      <div class="section-tag">05 · Compensation</div>
      <div class="section-title">Pay, Income & Financial Retention</div>
      <div class="section-desc">Compensation is a fundamental retention lever. Analysing salary patterns reveals whether pay equity issues are silently driving attrition.</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="chart-card">
          <div class="chart-question">Are employees who leave being significantly underpaid compared to those who stay?</div>
          <div class="chart-insight">Income disparity between leavers and stayers directly quantifies the compensation premium required to retain talent.</div>
        </div>
        """, unsafe_allow_html=True)
        inc_data = dff.groupby('Attrition')['MonthlyIncome'].mean().round(0)

        fig, ax = plt.subplots(figsize=(6,4))
        style_fig(fig)
        bars = ax.bar(['Stayed','Left'], [inc_data['No'], inc_data['Yes']],
                      color=[COLORS['no'], COLORS['yes']], edgecolor='none', alpha=0.9, width=0.5)
        for bar, val in zip(bars, [inc_data['No'], inc_data['Yes']]):
            ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+50,
                    f"${val:,.0f}", ha='center', color=COLORS['text'], fontsize=13, fontweight='800')
        gap = inc_data['No'] - inc_data['Yes']
        ax.annotate('', xy=(1, inc_data['Yes']+200), xytext=(0, inc_data['No']-200),
                    arrowprops=dict(arrowstyle='<->', color=COLORS['accent'], lw=2))
        ax.text(0.5, (inc_data['No']+inc_data['Yes'])/2, f"  Δ ${gap:,.0f}\n  gap",
                ha='left', color=COLORS['accent'], fontsize=10, fontweight='700')
        ax.set_ylabel("Average Monthly Income ($)", color=COLORS['muted'])
        ax.set_title("Monthly Income: Stayed vs Left", color=COLORS['text'], fontsize=11)
        for t in ax.get_xticklabels(): t.set_color(COLORS['text'])
        st.pyplot(fig, use_container_width=True); plt.close()
        st.markdown(f"""
        <div class="insight-box">
          💡 Employees who left earned <strong>${inc_data['Yes']:,.0f}/month</strong> on average vs <strong>${inc_data['No']:,.0f}</strong> for those who stayed — 
          a <strong>${inc_data['No']-inc_data['Yes']:,.0f} gap (30%)</strong>. This strongly suggests targeted salary reviews, 
          especially for roles with high turnover.
        </div>""", unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="chart-card">
          <div class="chart-question">How does monthly income distribution differ between leavers and stayers?</div>
          <div class="chart-insight">Distribution shapes reveal whether low pay is universal among leavers or concentrated in a specific salary band.</div>
        </div>
        """, unsafe_allow_html=True)
        fig, ax = plt.subplots(figsize=(6,4))
        style_fig(fig)
        for label, color, linestyle in [('No', COLORS['no'], '-'), ('Yes', COLORS['yes'], '--')]:
            subset = dff[dff['Attrition']==label]['MonthlyIncome']
            ax.hist(subset, bins=30, alpha=0.45, color=color, edgecolor='none', density=True)
            subset.plot.kde(ax=ax, color=color, linewidth=2.5, linestyle=linestyle,
                            label=f"{'Stayed' if label=='No' else 'Left'}")
        ax.set_xlabel("Monthly Income ($)", color=COLORS['muted'])
        ax.set_ylabel("Density", color=COLORS['muted'])
        ax.set_title("Income Distribution: Leavers vs Stayers", color=COLORS['text'], fontsize=11)
        ax.legend(facecolor=COLORS['bg'], edgecolor=COLORS['grid'], labelcolor=COLORS['muted'])
        st.pyplot(fig, use_container_width=True); plt.close()
        st.markdown("""
        <div class="insight-box">
          💡 Leavers' income distribution is <strong>heavily left-skewed</strong> (clustered at lower salaries), 
          while stayers show a broader distribution extending to higher incomes. The peak attrition risk zone is the 
          <strong>$2,000–$4,000/month band</strong>.
        </div>""", unsafe_allow_html=True)

    st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="chart-card">
          <div class="chart-question">Does a higher salary hike keep employees from leaving?</div>
          <div class="chart-insight">Raises signal that the organization values its employees. Analysing hike% vs attrition shows if increments are effective retention tools.</div>
        </div>
        """, unsafe_allow_html=True)
        hike_bins = pd.cut(dff['PercentSalaryHike'], bins=[10,12,14,16,18,26],
                           labels=['11-12%','13-14%','15-16%','17-18%','19%+'])
        hike_rate = dff.groupby(hike_bins, observed=True)['Attrition_num'].mean()*100

        fig, ax = plt.subplots(figsize=(6,4))
        style_fig(fig)
        bar_colors_h = [COLORS['yes'] if r > 16 else COLORS['no'] for r in hike_rate]
        bars = ax.bar(hike_rate.index, hike_rate.values, color=bar_colors_h, edgecolor='none', alpha=0.9, width=0.55)
        for bar, val in zip(bars, hike_rate.values):
            ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.4,
                    f"{val:.1f}%", ha='center', color=COLORS['text'], fontsize=11, fontweight='800')
        ax.set_ylabel("Attrition Rate (%)", color=COLORS['muted'])
        ax.set_title("Attrition Rate by Salary Hike %", color=COLORS['text'], fontsize=11)
        for t in ax.get_xticklabels(): t.set_color(COLORS['text']); t.set_fontsize(9)
        st.pyplot(fig, use_container_width=True); plt.close()
        st.markdown("""
        <div class="insight-box">
          💡 Salary hike % doesn't show a clean inverse correlation — suggesting increments alone aren't sufficient retention drivers. 
          <strong>Total compensation package, career growth, and culture matter more</strong> than the annual hike percentage.
        </div>""", unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="chart-card">
          <div class="chart-question">Do employees with longer total work experience tend to stay?</div>
          <div class="chart-insight">Total working years captures career maturity — senior professionals often have more to lose and are harder to poach.</div>
        </div>
        """, unsafe_allow_html=True)
        exp_bins = pd.cut(dff['TotalWorkingYears'], bins=[-1,2,5,10,20,40],
                          labels=['0-2 yr','3-5 yr','6-10 yr','11-20 yr','20+ yr'])
        exp_rate = dff.groupby(exp_bins, observed=True)['Attrition_num'].mean()*100

        fig, ax = plt.subplots(figsize=(6,4))
        style_fig(fig)
        bar_colors_exp = [COLORS['yes'] if r > 16 else COLORS['primary'] for r in exp_rate]
        bars = ax.bar(exp_rate.index, exp_rate.values, color=bar_colors_exp, edgecolor='none', alpha=0.9, width=0.6)
        for bar, val in zip(bars, exp_rate.values):
            ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.4,
                    f"{val:.1f}%", ha='center', color=COLORS['text'], fontsize=11, fontweight='800')
        ax.set_ylabel("Attrition Rate (%)", color=COLORS['muted'])
        ax.set_title("Attrition Rate by Total Working Years", color=COLORS['text'], fontsize=11)
        for t in ax.get_xticklabels(): t.set_color(COLORS['text']); t.set_fontsize(9)
        st.pyplot(fig, use_container_width=True); plt.close()
        st.markdown("""
        <div class="insight-box">
          💡 <strong>Employees with 0-2 years of total experience have the highest attrition (32%+)</strong>. 
          These are typically early-career employees still exploring options. Experience-based retention programs 
          and structured career coaching can meaningfully improve outcomes.
        </div>""", unsafe_allow_html=True)


# ── Page: Full Dashboard ───────────────────────────────────────────────────────
elif "Dashboard" in page:
    st.markdown("""
    <div class="dashboard-header">
      <div class="dashboard-header-title">📊 Executive HR Analytics Dashboard</div>
      <div class="dashboard-header-sub">
        Comprehensive overview of all attrition trends, drivers, and risk factors — designed for C-suite and senior HR leadership
      </div>
    </div>
    """, unsafe_allow_html=True)

    # Row 0 – KPI Strip
    total = len(dff); left = dff['Attrition_num'].sum(); stayed = total - left
    rate = round(left/total*100,1); avg_income = round(dff['MonthlyIncome'].mean(),0)
    avg_tenure = round(dff['YearsAtCompany'].mean(),1)

    st.markdown(f"""
    <div class="kpi-grid">
      <div class="kpi-card red"><span class="kpi-icon">⚠️</span>
        <div class="kpi-value">{rate}%</div><div class="kpi-label">Attrition Rate</div>
        <div class="kpi-delta warn">▲ {left} employees</div></div>
      <div class="kpi-card green"><span class="kpi-icon">✅</span>
        <div class="kpi-value">{stayed:,}</div><div class="kpi-label">Retained</div>
        <div class="kpi-delta ok">● {round(stayed/total*100,1)}% retention</div></div>
      <div class="kpi-card blue"><span class="kpi-icon">💵</span>
        <div class="kpi-value">${avg_income:,.0f}</div><div class="kpi-label">Avg Income/Mo</div>
        <div class="kpi-delta info">● All employees</div></div>
      <div class="kpi-card purple"><span class="kpi-icon">🕐</span>
        <div class="kpi-value">{avg_tenure} yrs</div><div class="kpi-label">Avg Tenure</div>
        <div class="kpi-delta note">● Years at company</div></div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)

    # ── Row 1 – 3 charts ──────────────────────────────────────────────────────
    st.markdown("### 🎯 Attrition Overview")
    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("**Overall Split**")
        counts = dff['Attrition'].value_counts()
        fig, ax = plt.subplots(figsize=(4,3.5))
        style_fig(fig)
        wedge_props = {'linewidth': 2.5, 'edgecolor': COLORS['bg']}
        patches, texts, autotexts = ax.pie(counts, labels=['Stayed','Left'],
            colors=[COLORS['no'], COLORS['yes']], autopct='%1.1f%%',
            startangle=90, wedgeprops=wedge_props, pctdistance=0.75, explode=[0,0.06])
        for t in texts: t.set_color(COLORS['text']); t.set_fontsize(9)
        for at in autotexts: at.set_color('white'); at.set_fontsize(8); at.set_fontweight('700')
        centre = plt.Circle((0,0),0.5,fc=COLORS['bg']); ax.add_patch(centre)
        ax.text(0,0,f"{rate}%\nLeft", ha='center', va='center',
                color=COLORS['yes'], fontsize=11, fontweight='800')
        st.pyplot(fig, use_container_width=True); plt.close()

    with c2:
        st.markdown("**By Department**")
        dept_data = dff.groupby('Department')['Attrition_num'].agg(['sum','count']).reset_index()
        dept_data['rate'] = dept_data['sum']/dept_data['count']*100
        dept_data = dept_data.sort_values('rate')
        fig, ax = plt.subplots(figsize=(4,3.5)); style_fig(fig)
        cols = [COLORS['yes'] if r > 16 else COLORS['primary'] for r in dept_data['rate']]
        bars = ax.barh(dept_data['Department'], dept_data['rate'], color=cols, height=0.45, edgecolor='none')
        for bar, val in zip(bars, dept_data['rate']):
            ax.text(val+0.3, bar.get_y()+bar.get_height()/2, f"{val:.0f}%",
                    va='center', color=COLORS['text'], fontsize=9, fontweight='700')
        ax.set_xlim(0,27)
        for t in ax.get_yticklabels(): t.set_color(COLORS['text']); t.set_fontsize(8)
        st.pyplot(fig, use_container_width=True); plt.close()

    with c3:
        st.markdown("**Overtime Impact**")
        ot_data = dff.groupby('OverTime')['Attrition_num'].mean()*100
        fig, ax = plt.subplots(figsize=(4,3.5)); style_fig(fig)
        bars = ax.bar(['No OT','Yes OT'], ot_data.values,
                      color=[COLORS['no'], COLORS['yes']], edgecolor='none', width=0.5)
        for bar, val in zip(bars, ot_data.values):
            ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.5,
                    f"{val:.1f}%", ha='center', color=COLORS['text'], fontsize=13, fontweight='800')
        for t in ax.get_xticklabels(): t.set_color(COLORS['text'])
        ax.set_ylabel("%", color=COLORS['muted']); ax.set_ylim(0,55)
        st.pyplot(fig, use_container_width=True); plt.close()

    st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)
    st.markdown("### 👥 Demographics & Roles")
    c4, c5, c6 = st.columns(3)

    with c4:
        st.markdown("**By Age Group**")
        age_rate = dff.groupby('AgeGroup', observed=True)['Attrition_num'].mean()*100
        fig, ax = plt.subplots(figsize=(4,3.5)); style_fig(fig)
        bars = ax.bar(age_rate.index, age_rate.values,
                      color=[COLORS['yes'] if r>20 else COLORS['primary'] for r in age_rate],
                      edgecolor='none', width=0.6)
        for bar, val in zip(bars, age_rate.values):
            ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.4,
                    f"{val:.0f}%", ha='center', color=COLORS['text'], fontsize=9, fontweight='700')
        for t in ax.get_xticklabels(): t.set_color(COLORS['text']); t.set_fontsize(8)
        ax.set_ylabel("%", color=COLORS['muted'])
        st.pyplot(fig, use_container_width=True); plt.close()

    with c5:
        st.markdown("**By Marital Status**")
        mar_rate = dff.groupby('MaritalStatus')['Attrition_num'].mean()*100
        fig, ax = plt.subplots(figsize=(4,3.5)); style_fig(fig)
        bars = ax.bar(mar_rate.index, mar_rate.values,
                      color=[COLORS['yes'] if r>16 else COLORS['primary'] for r in mar_rate],
                      edgecolor='none', width=0.5)
        for bar, val in zip(bars, mar_rate.values):
            ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.4,
                    f"{val:.1f}%", ha='center', color=COLORS['text'], fontsize=12, fontweight='800')
        for t in ax.get_xticklabels(): t.set_color(COLORS['text']); t.set_fontsize(9)
        ax.set_ylabel("%", color=COLORS['muted'])
        st.pyplot(fig, use_container_width=True); plt.close()

    with c6:
        st.markdown("**By Business Travel**")
        bt_rate = dff.groupby('BusinessTravel')['Attrition_num'].mean()*100
        labels = ['Non-Travel', 'Travel\nFrequently', 'Travel\nRarely']
        fig, ax = plt.subplots(figsize=(4,3.5)); style_fig(fig)
        bars = ax.bar(labels, bt_rate.values,
                      color=[COLORS['no'] if r<16 else COLORS['yes'] for r in bt_rate],
                      edgecolor='none', width=0.5)
        for bar, val in zip(bars, bt_rate.values):
            ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.4,
                    f"{val:.1f}%", ha='center', color=COLORS['text'], fontsize=11, fontweight='700')
        for t in ax.get_xticklabels(): t.set_color(COLORS['text']); t.set_fontsize(8)
        ax.set_ylabel("%", color=COLORS['muted'])
        st.pyplot(fig, use_container_width=True); plt.close()

    st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)
    st.markdown("### 😊 Satisfaction, Compensation & Risk")
    c7, c8, c9 = st.columns(3)

    with c7:
        st.markdown("**Job Satisfaction vs Attrition**")
        js_rate = dff.groupby('JobSatisfaction')['Attrition_num'].mean()*100
        fig, ax = plt.subplots(figsize=(4,3.5)); style_fig(fig)
        bars = ax.bar([f"L{i}" for i in js_rate.index], js_rate.values,
                      color=['#ef4444','#f97316','#eab308','#10b981'], edgecolor='none', width=0.6)
        for bar, val in zip(bars, js_rate.values):
            ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.4,
                    f"{val:.0f}%", ha='center', color=COLORS['text'], fontsize=11, fontweight='700')
        for t in ax.get_xticklabels(): t.set_color(COLORS['text'])
        ax.set_ylabel("%", color=COLORS['muted'])
        st.pyplot(fig, use_container_width=True); plt.close()

    with c8:
        st.markdown("**Income Gap: Left vs Stayed**")
        inc_data = dff.groupby('Attrition')['MonthlyIncome'].mean().round(0)
        fig, ax = plt.subplots(figsize=(4,3.5)); style_fig(fig)
        bars = ax.bar(['Stayed','Left'], [inc_data['No'], inc_data['Yes']],
                      color=[COLORS['no'], COLORS['yes']], edgecolor='none', width=0.5)
        for bar, val in zip(bars, [inc_data['No'], inc_data['Yes']]):
            ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+50,
                    f"${val:,.0f}", ha='center', color=COLORS['text'], fontsize=10, fontweight='800')
        for t in ax.get_xticklabels(): t.set_color(COLORS['text'])
        ax.set_ylabel("Avg Monthly $", color=COLORS['muted'])
        st.pyplot(fig, use_container_width=True); plt.close()

    with c9:
        st.markdown("**Stock Options vs Attrition**")
        stock_rate = dff.groupby('StockOptionLevel')['Attrition_num'].mean()*100
        fig, ax = plt.subplots(figsize=(4,3.5)); style_fig(fig)
        bars = ax.bar([f"L{i}" for i in stock_rate.index], stock_rate.values,
                      color=[COLORS['yes'] if r>16 else COLORS['no'] for r in stock_rate],
                      edgecolor='none', width=0.6)
        for bar, val in zip(bars, stock_rate.values):
            ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.4,
                    f"{val:.0f}%", ha='center', color=COLORS['text'], fontsize=11, fontweight='700')
        for t in ax.get_xticklabels(): t.set_color(COLORS['text'])
        ax.set_ylabel("%", color=COLORS['muted'])
        st.pyplot(fig, use_container_width=True); plt.close()

    st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)

    # Job role heatmap
    st.markdown("### 🔥 Job Role Risk Heatmap")
    role_data = dff.groupby('JobRole')['Attrition_num'].agg(['sum','count']).reset_index()
    role_data['rate'] = (role_data['sum']/role_data['count']*100).round(1)
    role_data = role_data.sort_values('rate', ascending=False)

    fig, ax = plt.subplots(figsize=(14, 3))
    style_fig(fig)
    # Create a heatmap-style bar
    cmap = plt.get_cmap('RdYlGn_r')
    norm = plt.Normalize(0, 45)
    for i, (_, row) in enumerate(role_data.iterrows()):
        color = cmap(norm(row['rate']))
        ax.barh(0, 1, left=i, color=color, edgecolor=COLORS['bg'], linewidth=2, height=0.8)
        ax.text(i+0.5, 0, f"{row['JobRole']}\n{row['rate']:.0f}%",
                ha='center', va='center', color='white' if row['rate']>20 else '#1a1a1a',
                fontsize=8.5, fontweight='700')
    ax.set_xlim(0, len(role_data))
    ax.set_ylim(-0.5, 0.5)
    ax.axis('off')
    ax.set_title("Attrition Rate by Job Role (Red = High Risk, Green = Low Risk)",
                 color=COLORS['text'], fontsize=11, pad=12)
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=norm)
    sm.set_array([])
    cbar = plt.colorbar(sm, ax=ax, orientation='horizontal', fraction=0.05, pad=0.2, aspect=40)
    cbar.ax.tick_params(labelsize=8, colors=COLORS['muted'])
    cbar.set_label("Attrition Rate (%)", color=COLORS['muted'], fontsize=9)
    st.pyplot(fig, use_container_width=True); plt.close()

    st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)

    # Final summary box
    st.markdown("""
    <div style="background: linear-gradient(135deg, rgba(99,102,241,0.12), rgba(139,92,246,0.12));
                border: 1px solid rgba(99,102,241,0.35); border-radius: 16px; padding: 32px 36px;
                margin: 8px 0 24px 0;">
      <div style="font-family:'Playfair Display',serif; font-size:1.4rem; color:#c7d2fe; font-weight:700; margin-bottom:16px;">
        🎯 Executive Summary — Key Findings
      </div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:16px; color:#94a3b8; font-size:0.88rem; line-height:1.7">
        <div>
          <strong style="color:#f1f5f9">🔴 Highest Risk Segments</strong><br>
          • Sales Representatives (39.8% attrition)<br>
          • Age 18-25 cohort (34.8%)<br>
          • Overtime workers (30.5% vs 10.4%)<br>
          • Single employees (25.5%)<br>
          • No stock options (24.4%)
        </div>
        <div>
          <strong style="color:#f1f5f9">🟢 Retention Success Factors</strong><br>
          • Research Directors show near-zero churn (2.5%)<br>
          • Managers and senior staff are stable (4.9%)<br>
          • High job satisfaction = 11.3% attrition only<br>
          • Stock option Level 2 = 7.6% (lowest)<br>
          • Non-travelers churn at just 8%
        </div>
        <div>
          <strong style="color:#f1f5f9">💰 Compensation Insights</strong><br>
          • Leavers earn 30% less than stayers<br>
          • Peak attrition in $2K–$4K income band<br>
          • Salary hike % alone ≠ retention signal<br>
          • Equity/stock options strongly predict retention
        </div>
        <div>
          <strong style="color:#f1f5f9">⚡ Immediate Action Items</strong><br>
          • Review overtime policies in Sales/HR<br>
          • Launch junior employee mentorship programs<br>
          • Extend stock option eligibility broadly<br>
          • Invest in environment improvements<br>
          • Introduce remote/hybrid for far-commuters
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

# ── Footer ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center; padding: 32px 0 16px 0; color:#334155; font-size:0.78rem; letter-spacing:0.1em">
  HR ANALYTICS INTELLIGENCE PLATFORM · BUILT WITH STREAMLIT & MATPLOTLIB · IBM HR ATTRITION DATASET
</div>
""", unsafe_allow_html=True)
