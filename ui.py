"""Vision Pro-inspired glassmorphism UI layer for the Streamlit frontend."""

from __future__ import annotations

import streamlit as st

GLASS_PLOT_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(255,255,255,0.04)",
    font=dict(
        family="-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Inter', sans-serif",
        color="#E8ECF4",
        size=13,
    ),
    title=dict(font=dict(size=18, color="#F5F5F7")),
    margin=dict(l=24, r=24, t=64, b=24),
    hoverlabel=dict(
        bgcolor="rgba(14, 19, 32, 0.92)",
        bordercolor="rgba(255,255,255,0.18)",
        font=dict(color="#F5F5F7"),
    ),
    legend=dict(
        bgcolor="rgba(255,255,255,0.06)",
        bordercolor="rgba(255,255,255,0.12)",
        borderwidth=1,
    ),
    xaxis=dict(
        gridcolor="rgba(255,255,255,0.08)",
        zerolinecolor="rgba(255,255,255,0.12)",
        linecolor="rgba(255,255,255,0.15)",
        tickfont=dict(color="rgba(245,245,247,0.72)"),
        title_font=dict(color="rgba(245,245,247,0.85)"),
    ),
    yaxis=dict(
        gridcolor="rgba(255,255,255,0.08)",
        zerolinecolor="rgba(255,255,255,0.12)",
        linecolor="rgba(255,255,255,0.15)",
        tickfont=dict(color="rgba(245,245,247,0.72)"),
        title_font=dict(color="rgba(245,245,247,0.85)"),
    ),
    coloraxis_colorbar=dict(
        bgcolor="rgba(255,255,255,0.04)",
        bordercolor="rgba(255,255,255,0.12)",
        tickfont=dict(color="rgba(245,245,247,0.72)"),
        title=dict(font=dict(color="rgba(245,245,247,0.85)")),
    ),
)

GLOBAL_STYLES = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --glass-bg: rgba(255, 255, 255, 0.07);
    --glass-bg-strong: rgba(255, 255, 255, 0.11);
    --glass-border: rgba(255, 255, 255, 0.16);
    --glass-highlight: rgba(255, 255, 255, 0.28);
    --glass-blur: 28px;
    --accent-cyan: #64D2FF;
    --accent-blue: #0A84FF;
    --accent-purple: #BF5AF2;
    --accent-green: #30D158;
    --accent-amber: #FFD60A;
    --accent-red: #FF453A;
    --text-primary: #F5F5F7;
    --text-secondary: rgba(245, 245, 247, 0.72);
    --text-muted: rgba(245, 245, 247, 0.52);
    --radius-xl: 28px;
    --radius-lg: 22px;
    --radius-md: 16px;
    --shadow-glass: 0 18px 60px rgba(0, 0, 0, 0.42), inset 0 1px 0 rgba(255,255,255,0.14);
    --shadow-soft: 0 10px 40px rgba(0, 0, 0, 0.28);
    --transition: 220ms cubic-bezier(0.22, 1, 0.36, 1);
}

html, body, [class*="css"] {
    font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Inter', sans-serif !important;
    color: var(--text-primary);
}

.stApp {
    background:
        radial-gradient(circle at 12% 18%, rgba(100, 210, 255, 0.18), transparent 28%),
        radial-gradient(circle at 88% 12%, rgba(191, 90, 242, 0.16), transparent 26%),
        radial-gradient(circle at 72% 82%, rgba(10, 132, 255, 0.14), transparent 30%),
        radial-gradient(circle at 18% 78%, rgba(48, 209, 88, 0.08), transparent 24%),
        linear-gradient(160deg, #06080F 0%, #0B1020 42%, #10182A 100%);
    background-attachment: fixed;
}

.stApp::before {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    background:
        radial-gradient(circle at 50% 0%, rgba(255,255,255,0.05), transparent 35%);
    z-index: 0;
}

.block-container {
    padding-top: 1.4rem;
    padding-bottom: 3rem;
    max-width: 1380px;
}

#MainMenu, footer, header[data-testid="stHeader"] {
    visibility: hidden;
    height: 0;
}

[data-testid="stSidebar"] {
    background: rgba(10, 14, 24, 0.58) !important;
    backdrop-filter: blur(var(--glass-blur)) saturate(180%);
    -webkit-backdrop-filter: blur(var(--glass-blur)) saturate(180%);
    border-right: 1px solid var(--glass-border);
    box-shadow: inset -1px 0 0 rgba(255,255,255,0.05);
}

[data-testid="stSidebar"] > div:first-child {
    background: transparent !important;
    padding-top: 1.2rem;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h1,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h2,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h3 {
    color: var(--text-primary) !important;
    letter-spacing: -0.02em;
}

[data-testid="stSidebar"] .stSlider label,
[data-testid="stSidebar"] .stSlider [data-testid="stWidgetLabel"] p {
    color: var(--text-secondary) !important;
    font-weight: 600 !important;
    font-size: 0.88rem !important;
}

[data-testid="stSidebar"] [data-baseweb="slider"] div {
    transition: var(--transition);
}

[data-testid="stSidebar"] [data-baseweb="slider"] [role="slider"] {
    box-shadow: 0 0 0 4px rgba(100, 210, 255, 0.18), 0 8px 24px rgba(100, 210, 255, 0.35);
}

.hero-shell {
    position: relative;
    padding: 2rem 2.2rem 1.8rem;
    border-radius: var(--radius-xl);
    background: linear-gradient(135deg, rgba(255,255,255,0.12), rgba(255,255,255,0.04));
    border: 1px solid var(--glass-border);
    box-shadow: var(--shadow-glass);
    backdrop-filter: blur(calc(var(--glass-blur) + 8px)) saturate(180%);
    -webkit-backdrop-filter: blur(calc(var(--glass-blur) + 8px)) saturate(180%);
    overflow: hidden;
    margin-bottom: 1.4rem;
}

.hero-shell::before {
    content: "";
    position: absolute;
    inset: 0;
    background:
        radial-gradient(circle at 85% 20%, rgba(100, 210, 255, 0.22), transparent 28%),
        radial-gradient(circle at 10% 80%, rgba(191, 90, 242, 0.16), transparent 30%);
    pointer-events: none;
}

.hero-shell::after {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.45), transparent);
}

.hero-kicker {
    position: relative;
    display: inline-flex;
    align-items: center;
    gap: 0.55rem;
    padding: 0.45rem 0.85rem;
    border-radius: 999px;
    background: rgba(100, 210, 255, 0.12);
    border: 1px solid rgba(100, 210, 255, 0.28);
    color: var(--accent-cyan);
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 1rem;
}

.hero-title {
    position: relative;
    margin: 0;
    font-size: clamp(1.9rem, 3vw, 2.8rem);
    line-height: 1.05;
    letter-spacing: -0.04em;
    font-weight: 800;
    background: linear-gradient(180deg, #FFFFFF 0%, rgba(245,245,247,0.82) 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-subtitle {
    position: relative;
    margin: 0.85rem 0 0;
    max-width: 760px;
    color: var(--text-secondary);
    font-size: 1.02rem;
    line-height: 1.65;
}

.section-heading {
    position: relative;
    margin: 0 0 0.35rem;
    font-size: 1.35rem;
    font-weight: 700;
    letter-spacing: -0.03em;
    color: var(--text-primary);
}

.section-copy {
    margin: 0 0 1rem;
    color: var(--text-secondary);
    line-height: 1.6;
}

.sidebar-panel {
    padding: 1rem 0.2rem 0.4rem;
}

.sidebar-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.35rem 0.7rem;
    border-radius: 999px;
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.12);
    color: var(--text-secondary);
    font-size: 0.75rem;
    font-weight: 600;
    margin-bottom: 0.8rem;
}

[data-testid="stMetric"] {
    background: linear-gradient(180deg, rgba(255,255,255,0.11), rgba(255,255,255,0.05));
    border: 1px solid var(--glass-border);
    border-radius: var(--radius-lg);
    padding: 1rem 1.05rem 0.95rem;
    box-shadow: var(--shadow-soft);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    transition: transform var(--transition), box-shadow var(--transition), border-color var(--transition);
}

[data-testid="stMetric"]:hover {
    transform: translateY(-3px);
    border-color: rgba(100, 210, 255, 0.28);
    box-shadow: 0 16px 40px rgba(0, 0, 0, 0.34), 0 0 0 1px rgba(100, 210, 255, 0.12);
}

[data-testid="stMetricLabel"] {
    color: var(--text-muted) !important;
    font-size: 0.82rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.02em;
    text-transform: uppercase;
}

[data-testid="stMetricValue"] {
    color: var(--text-primary) !important;
    font-size: 1.65rem !important;
    font-weight: 800 !important;
    letter-spacing: -0.03em;
}

[data-testid="stMetricDelta"] {
    font-weight: 600 !important;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(180deg, rgba(255,255,255,0.09), rgba(255,255,255,0.04));
    border: 1px solid var(--glass-border) !important;
    border-radius: var(--radius-xl) !important;
    padding: 1.15rem 1.2rem 1.25rem !important;
    box-shadow: var(--shadow-glass);
    backdrop-filter: blur(var(--glass-blur)) saturate(160%);
    -webkit-backdrop-filter: blur(var(--glass-blur)) saturate(160%);
}

.stTabs [data-baseweb="tab-list"] {
    gap: 0.55rem;
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 999px;
    padding: 0.35rem;
    backdrop-filter: blur(18px);
}

.stTabs [data-baseweb="tab"] {
    height: 3rem;
    border-radius: 999px !important;
    padding: 0 1.15rem !important;
    background: transparent !important;
    color: var(--text-secondary) !important;
    font-weight: 600 !important;
    transition: var(--transition);
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, rgba(100, 210, 255, 0.22), rgba(10, 132, 255, 0.18)) !important;
    color: var(--text-primary) !important;
    box-shadow: inset 0 1px 0 rgba(255,255,255,0.18), 0 10px 24px rgba(10, 132, 255, 0.18);
}

.stTabs [data-baseweb="tab-panel"] {
    padding-top: 1.2rem;
}

.stTabs [data-baseweb="tab-highlight"] {
    background-color: transparent !important;
}

[data-testid="stAlert"] {
    border-radius: var(--radius-lg) !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    backdrop-filter: blur(18px);
    box-shadow: var(--shadow-soft);
}

div[data-testid="stAlert"][data-baseweb="notification"] {
    background: rgba(255,255,255,0.06) !important;
}

.stSuccess, [data-testid="stNotificationContentSuccess"] {
    background: linear-gradient(135deg, rgba(48, 209, 88, 0.16), rgba(255,255,255,0.05)) !important;
    border-color: rgba(48, 209, 88, 0.28) !important;
}

.stInfo, [data-testid="stNotificationContentInfo"] {
    background: linear-gradient(135deg, rgba(100, 210, 255, 0.16), rgba(255,255,255,0.05)) !important;
    border-color: rgba(100, 210, 255, 0.28) !important;
}

.stWarning, [data-testid="stNotificationContentWarning"] {
    background: linear-gradient(135deg, rgba(255, 214, 10, 0.14), rgba(255,255,255,0.05)) !important;
    border-color: rgba(255, 214, 10, 0.28) !important;
}

.stError, [data-testid="stNotificationContentError"] {
    background: linear-gradient(135deg, rgba(255, 69, 58, 0.16), rgba(255,255,255,0.05)) !important;
    border-color: rgba(255, 69, 58, 0.28) !important;
}

[data-testid="stTextInput"] label p,
[data-testid="stDownloadButton"] label p,
[data-testid="stWidgetLabel"] p {
    color: var(--text-secondary) !important;
    font-weight: 600 !important;
}

[data-testid="stTextInput"] input {
    background: rgba(255,255,255,0.06) !important;
    border: 1px solid rgba(255,255,255,0.14) !important;
    border-radius: 14px !important;
    color: var(--text-primary) !important;
    padding: 0.8rem 0.95rem !important;
    transition: var(--transition);
}

[data-testid="stTextInput"] input:focus {
    border-color: rgba(100, 210, 255, 0.45) !important;
    box-shadow: 0 0 0 4px rgba(100, 210, 255, 0.14) !important;
}

.stButton > button,
[data-testid="stDownloadButton"] button,
[data-testid="baseButton-secondary"] {
    background: linear-gradient(135deg, rgba(100, 210, 255, 0.24), rgba(10, 132, 255, 0.28)) !important;
    color: var(--text-primary) !important;
    border: 1px solid rgba(100, 210, 255, 0.35) !important;
    border-radius: 16px !important;
    padding: 0.72rem 1.15rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.01em;
    box-shadow: 0 10px 30px rgba(10, 132, 255, 0.22), inset 0 1px 0 rgba(255,255,255,0.18);
    transition: transform var(--transition), box-shadow var(--transition), border-color var(--transition);
}

.stButton > button:hover,
[data-testid="stDownloadButton"] button:hover,
[data-testid="baseButton-secondary"]:hover {
    transform: translateY(-2px);
    border-color: rgba(100, 210, 255, 0.55) !important;
    box-shadow: 0 16px 36px rgba(10, 132, 255, 0.28), 0 0 24px rgba(100, 210, 255, 0.18);
}

[data-testid="stPlotlyChart"],
[data-testid="stPyplotGlobalToolbar"] {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: var(--radius-lg);
    padding: 0.35rem;
    box-shadow: inset 0 1px 0 rgba(255,255,255,0.05);
}

[data-testid="stDataFrame"] {
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: var(--radius-lg);
    overflow: hidden;
    box-shadow: var(--shadow-soft);
}

[data-testid="stDataFrame"] [data-testid="stTable"] {
    background: rgba(255,255,255,0.04);
}

[data-testid="stCaptionContainer"] {
    color: var(--text-muted) !important;
}

hr, [data-testid="stDivider"] {
    border: none !important;
    height: 1px !important;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.16), transparent) !important;
    margin: 1.4rem 0 !important;
}

h1, h2, h3, h4, h5, h6 {
    letter-spacing: -0.03em !important;
}

@media (max-width: 768px) {
    .hero-shell {
        padding: 1.35rem 1.2rem 1.2rem;
    }

    [data-testid="stMetric"] {
        margin-bottom: 0.5rem;
    }

    .stTabs [data-baseweb="tab-list"] {
        flex-wrap: wrap;
    }
}
</style>
"""


def inject_global_styles() -> None:
    st.markdown(GLOBAL_STYLES, unsafe_allow_html=True)


def render_hero() -> None:
    st.markdown(
        """
        <div class="hero-shell">
            <div class="hero-kicker">Vision Pro Industrial Suite</div>
            <h1 class="hero-title">Enterprise Predictive Maintenance Platform</h1>
            <p class="hero-subtitle">
                Real-time machine intelligence powered by <strong>Binary XGBoost</strong>,
                a <strong>Physics Diagnostics Engine</strong>, and <strong>Isolation Forest</strong>
                anomaly detection — presented in a spatial, glass-native command center.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_sidebar_header() -> None:
    st.markdown(
        """
        <div class="sidebar-panel">
            <div class="sidebar-badge">Live Simulation Controls</div>
            <div class="section-heading">Real-Time Machine Simulator</div>
            <p class="section-copy">Adjust sensor parameters to stress-test machine health in real time.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_section_heading(title: str, subtitle: str = "") -> None:
    subtitle_html = f'<p class="section-copy">{subtitle}</p>' if subtitle else ""
    st.markdown(
        f"""
        <div style="margin-bottom: 0.35rem;">
            <h3 class="section-heading">{title}</h3>
            {subtitle_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def glass_container():
    return st.container(border=True)


def style_plotly_figure(fig):
    fig.update_layout(**GLASS_PLOT_LAYOUT)
    return fig


def style_gauge_figure(fig):
    layout = dict(GLASS_PLOT_LAYOUT)
    layout["margin"] = dict(l=24, r=24, t=48, b=24)
    fig.update_layout(**layout)
    return fig
