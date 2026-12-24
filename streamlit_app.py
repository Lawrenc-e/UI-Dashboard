# streamlit_app.py — Mobile Money Dashboard (demo, responsive)
import streamlit as st
import plotly.graph_objects as go

st.set_page_config(
    page_title="Mauzo · Mobile Money",
    page_icon="",
    layout="wide",
    initial_sidebar_state="collapsed",
)

BRAND       = "#5B4FE9"
BRAND_DARK  = "#4338CA"
BRAND_SOFT  = "#EEECFD"
INK         = "#0F1222"
INK_SOFT    = "#5A6478"
MUTED       = "#8A94A6"
LINE        = "#EEF1F7"
BG          = "#F4F6FB"
GREEN       = "#00A870"
GREEN_SOFT  = "#E6F8F0"
RED         = "#E64545"
RED_SOFT    = "#FDECEC"
AMBER       = "#F59E0B"
AMBER_SOFT  = "#FEF3E2"
CURRENCY    = "KES"

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {{ font-family: 'Inter', sans-serif; }}
.stApp {{ background: {BG}; }}

#MainMenu, footer, header {{ visibility: hidden; }}
[data-testid="stToolbar"] {{ display: none; }}

.block-container {{
    max-width: 460px;
    padding-top: 1.4rem;
    padding-bottom: 3rem;
    margin: 0 auto;
}}

@media (min-width: 900px) {{
    .block-container {{
        max-width: 1080px;
        padding-top: 1.8rem;
        padding-left: 2.5rem;
        padding-right: 2.5rem;
    }}
}}

.app-header {{
    display:flex; justify-content:space-between; align-items:center;
    margin-bottom:20px;
}}
.app-header .eyebrow {{
    font-size:12px; color:{MUTED}; font-weight:500; letter-spacing:.3px;
}}
.app-header .who {{
    font-size:20px; font-weight:700; color:{INK}; margin-top:2px;
}}
.app-header .bell {{
    position:relative; width:42px; height:42px; border-radius:14px;
    background:#fff; display:flex; align-items:center; justify-content:center;
    box-shadow:0 4px 14px rgba(15,18,34,.06); font-size:18px;
}}
.app-header .bell .dot {{
    position:absolute; top:9px; right:10px; width:8px; height:8px;
    border-radius:50%; background:{RED}; border:2px solid #fff;
}}
.avatar {{
    width:42px; height:42px; border-radius:14px;
    background:linear-gradient(135deg,{BRAND},{BRAND_DARK});
    display:flex; align-items:center; justify-content:center;
    font-weight:700; color:#fff; font-size:14px;
}}

.balance-card {{
    position:relative; overflow:hidden;
    background: linear-gradient(135deg, {BRAND} 0%, {BRAND_DARK} 60%, #2E2A8F 100%);
    border-radius:26px; padding:24px; color:#fff;
    box-shadow:0 18px 40px rgba(91,79,233,.35);
    margin-bottom:8px;
}}
.balance-card::before {{
    content:""; position:absolute; width:220px; height:220px;
    border-radius:50%; background:rgba(255,255,255,.08);
    top:-90px; right:-70px;
}}
.balance-card::after {{
    content:""; position:absolute; width:150px; height:150px;
    border-radius:50%; background:rgba(255,255,255,.06);
    bottom:-70px; left:-40px;
}}
.bc-top {{ display:flex; justify-content:space-between; align-items:center; position:relative; z-index:1; }}
.bc-label {{ font-size:13px; opacity:.85; font-weight:500; }}
.bc-chip {{
    font-size:10px; font-weight:700; letter-spacing:1.4px;
    background:rgba(255,255,255,.18); padding:5px 10px; border-radius:20px;
}}
.bc-amount {{
    font-size:34px; font-weight:800; margin:12px 0 4px;
    letter-spacing:-1px; position:relative; z-index:1;
}}
.bc-amount .cents {{ font-size:20px; opacity:.75; font-weight:700; }}
.bc-bottom {{
    display:flex; justify-content:space-between; align-items:center;
    margin-top:14px; position:relative; z-index:1;
}}
.bc-account {{ font-size:12.5px; opacity:.8; letter-spacing:1px; }}
.bc-trend {{
    font-size:11.5px; font-weight:600; background:rgba(0,168,112,.22);
    color:#9CFFE0; padding:4px 9px; border-radius:20px;
}}

.section-row {{
    display:flex; justify-content:space-between; align-items:baseline;
    margin:24px 2px 12px;
}}
.section-row .title {{ font-size:15px; font-weight:700; color:{INK}; }}
.section-row .link  {{ font-size:12px; font-weight:600; color:{BRAND}; }}

.quick-row {{ display:flex; justify-content:space-between; gap:6px; flex-wrap:wrap; }}
.quick-item {{ display:flex; flex-direction:column; align-items:center; gap:8px; }}
.quick-avatar {{
    width:54px; height:54px; border-radius:50%;
    display:flex; align-items:center; justify-content:center;
    color:#fff; font-weight:700; font-size:15px;
    box-shadow:0 6px 16px rgba(15,18,34,.12);
    position:relative;
}}
.quick-avatar.add {{
    background:{BRAND_SOFT}; color:{BRAND};
    box-shadow:none; border:1.5px dashed #C9C4F5;
}}
.quick-name {{ font-size:11px; color:{INK_SOFT}; font-weight:500; }}

.tx-card {{
    background:#fff; border-radius:22px; padding:6px 16px;
    box-shadow:0 8px 24px rgba(15,18,34,.05);
}}
.tx-row {{
    display:flex; align-items:center; gap:13px;
    padding:14px 0; border-bottom:1px solid {LINE};
}}
.tx-row:last-child {{ border-bottom:none; }}
.tx-icon {{
    width:44px; height:44px; border-radius:14px; flex-shrink:0;
    display:flex; align-items:center; justify-content:center;
    font-size:18px; font-weight:700;
}}
.tx-icon.in  {{ background:{GREEN_SOFT}; color:{GREEN}; }}
.tx-icon.out {{ background:{RED_SOFT};   color:{RED}; }}
.tx-info {{ flex:1; min-width:0; }}
.tx-title {{
    font-size:13.5px; font-weight:600; color:{INK};
    white-space:nowrap; overflow:hidden; text-overflow:ellipsis;
}}
.tx-meta {{ display:flex; align-items:center; gap:6px; margin-top:3px; }}
.tx-sub {{ font-size:11.5px; color:{MUTED}; }}
.tx-tag {{
    font-size:9.5px; font-weight:700; letter-spacing:.3px;
    padding:2px 7px; border-radius:20px; text-transform:uppercase;
}}
.tx-tag.income  {{ background:{GREEN_SOFT}; color:{GREEN}; }}
.tx-tag.paybill {{ background:{AMBER_SOFT}; color:{AMBER}; }}
.tx-tag.airtime {{ background:{BRAND_SOFT}; color:{BRAND}; }}
.tx-tag.goods   {{ background:#EFF3FA; color:#5A6478; }}
.tx-amount {{ font-size:14px; font-weight:700; white-space:nowrap; }}
.tx-amount.in  {{ color:{GREEN}; }}
.tx-amount.out {{ color:{INK}; }}

div.stPlotlyChart, [data-testid="stPlotlyChart"] {{
    background:#fff; border-radius:22px; padding:12px 8px 4px;
    box-shadow:0 8px 24px rgba(15,18,34,.05);
}}

.confirm-bar {{
    margin-top:14px; padding:14px 16px; border-radius:18px;
    background:linear-gradient(135deg,{BRAND},{BRAND_DARK}); color:#fff;
    display:flex; justify-content:space-between; align-items:center;
    box-shadow:0 12px 28px rgba(91,79,233,.30);
}}
.confirm-bar .cb-label {{ font-size:11px; opacity:.8; }}
.confirm-bar .cb-name  {{ font-size:14px; font-weight:700; margin-top:2px; }}
.confirm-bar .cb-btn {{
    background:#fff; color:{BRAND}; font-weight:700; font-size:12.5px;
    padding:9px 16px; border-radius:14px;
}}

@media (min-width: 900px) {{
    .app-header .who {{ font-size:24px; }}
    .bc-amount {{ font-size:42px; }}
    .bc-amount .cents {{ font-size:24px; }}
    .section-row .title {{ font-size:16px; }}
}}
</style>
""", unsafe_allow_html=True)

state = st.session_state
state.setdefault("hide_balance", False)

balance        = 24580.50
account_last4  = "4521"
monthly_growth = "+4.2%"

contacts = [
    ("JM", "John",  "#6C5CE7"),
    ("AW", "Alice", "#00B894"),
    ("PK", "Peter", "#E17055"),
    ("SN", "Sarah", "#0984E3"),
]

transactions = [
    ("John Karisa",        "Today · 10:24 AM",   -1500.00, "out", "Sent",    "goods"),
    ("Alice Juma",      "Today · 8:12 AM",     3200.00, "in",  "Income",  "income"),
    ("KPLC Paybill",       "Yesterday · 6:45 PM", -870.50, "out", "Paybill", "paybill"),
    ("Airtime top-up",     "Yesterday · 1:20 PM", -100.00, "out", "Airtime", "airtime"),
    ("Peter Kamau",        "Yesterday · 9:05 AM", 5000.00, "in",  "Income",  "income"),
    ("Naivas Supermarket", "24 Nov · 5:30 PM",   -2340.00, "out", "Goods",   "goods"),
]

spending_days    = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
spending_amounts = [1200, 800, 2100, 640, 1750, 980, 430]

st.markdown(f"""
<div class="app-header">
  <div style="display:flex; gap:12px; align-items:center;">
    <div class="avatar">LJ</div>
    <div>
      <div class="eyebrow">Good morning</div>
      <div class="who">Lawrence</div>
    </div>
  </div>
  <div class="bell">🔔<span class="dot"></span></div>
</div>
""", unsafe_allow_html=True)

left_col, right_col = st.columns([1.05, 1], gap="large")

with left_col:
    if state.hide_balance:
        amount_html = f"{CURRENCY} ••••••"
    else:
        whole, cents = f"{balance:,.2f}".split(".")
        amount_html = f"{CURRENCY} {whole}<span class='cents'>.{cents}</span>"

    st.markdown(f"""
    <div class="balance-card">
      <div class="bc-top">
        <span class="bc-label">Available Balance</span>
        <span class="bc-chip">M‑PESA</span>
      </div>
      <div class="bc-amount">{amount_html}</div>
      <div class="bc-bottom">
        <span class="bc-account">•••• •••• {account_last4}</span>
        <span class="bc-trend">▲ {monthly_growth} this month</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    _, toggle_col = st.columns([3, 1])
    with toggle_col:
        if st.button("Hide" if not state.hide_balance else "Show",
                     key="toggle_balance", use_container_width=True):
            state.hide_balance = not state.hide_balance
            st.rerun()

    total_spend = sum(spending_amounts)
    st.markdown(
        f'<div class="section-row">'
        f'<span class="title">Spending · Last 7 Days</span>'
        f'<span class="link">{CURRENCY} {total_spend:,.0f}</span>'
        f'</div>',
        unsafe_allow_html=True,
    )

    peak_index = spending_amounts.index(max(spending_amounts))
    bar_colors = [BRAND if i != peak_index else BRAND_DARK
                  for i in range(len(spending_amounts))]

    fig = go.Figure(go.Bar(
        x=spending_days,
        y=spending_amounts,
        marker=dict(color=bar_colors, line=dict(width=0)),
        text=[f"{v:,.0f}" for v in spending_amounts],
        textposition="outside",
        textfont=dict(size=10, color=MUTED),
        hovertemplate=f"%{{x}}<br>{CURRENCY} %{{y:,.0f}} spent<extra></extra>",
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=4, r=4, t=22, b=4),
        height=240,
        showlegend=False,
        bargap=0.5,
        xaxis=dict(showgrid=False, tickfont=dict(size=11, color=MUTED), fixedrange=True),
        yaxis=dict(showgrid=True, gridcolor=LINE, zeroline=False,
                   tickfont=dict(size=10, color="#B0B8C8"),
                   nticks=4, fixedrange=True, visible=False),
    )
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

with right_col:
    st.markdown(
        '<div class="section-row"><span class="title">Quick Send</span>'
        '<span class="link">See all</span></div>',
        unsafe_allow_html=True,
    )
    pills = "".join(
        f'<div class="quick-item">'
        f'  <div class="quick-avatar" style="background:{color}">{initials}</div>'
        f'  <div class="quick-name">{name}</div>'
        f'</div>'
        for initials, name, color in contacts
    ) + (
        '<div class="quick-item">'
        '  <div class="quick-avatar add">＋</div>'
        '  <div class="quick-name">New</div>'
        '</div>'
    )
    st.markdown(f'<div class="quick-row">{pills}</div>', unsafe_allow_html=True)

    choice = st.selectbox(
        "Send money to",
        ["Select a recipient…"] + [name for _, name, _ in contacts],
        key="recipient_picker",
        label_visibility="collapsed",
    )
    if choice != "Select a recipient…":
        st.markdown(f"""
        <div class="confirm-bar">
          <div>
            <div class="cb-label">Ready to send to</div>
            <div class="cb-name">{choice}</div>
          </div>
          <div class="cb-btn">Continue →</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-row"><span class="title">Recent Activity</span>'
        '<span class="link">View all</span></div>',
        unsafe_allow_html=True,
    )
    rows = ""
    for title, subtitle, amount, kind, tag, tag_class in transactions:
        sign  = "+" if amount > 0 else "−"
        arrow = "↓" if amount > 0 else "↑"
        rows += (
            f'<div class="tx-row">'
            f'  <div class="tx-icon {kind}">{arrow}</div>'
            f'  <div class="tx-info">'
            f'    <div class="tx-title">{title}</div>'
            f'    <div class="tx-meta">'
            f'      <span class="tx-sub">{subtitle}</span>'
            f'      <span class="tx-tag {tag_class}">{tag}</span>'
            f'    </div>'
            f'  </div>'
            f'  <div class="tx-amount {kind}">{sign}{CURRENCY} {abs(amount):,.2f}</div>'
            f'</div>'
        )
    st.markdown(f'<div class="tx-card">{rows}</div>', unsafe_allow_html=True)

st.markdown(
    f'<div style="text-align:center; font-size:11px; color:{MUTED}; '
    f'margin-top:26px;">Demo data · Kasha Mobile Money</div>',
    unsafe_allow_html=True,
)