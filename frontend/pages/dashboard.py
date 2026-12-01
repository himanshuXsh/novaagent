import datetime
import html

import streamlit as st

st.set_page_config(layout="wide", initial_sidebar_state="expanded")

from frontend.components.cards import render_agent_card_nav, render_metric_card_icon
from frontend.components.charts import render_usage_chart
from frontend.components.layout.shell import render_sidebar, render_topbar
from frontend.utils.api_client import (
    fetch_balance,
    fetch_dashboard_activity,
    fetch_dashboard_charts,
    fetch_dashboard_metrics,
    fetch_user_profile,
)
from frontend.utils.css_loader import load_all_css

load_all_css()

if "jwt" not in st.session_state:
    st.switch_page("app.py")

jwt = st.session_state["jwt"]


@st.cache_data(ttl=60)
def load_core_metrics(token):
    return (
        fetch_user_profile(token),
        fetch_dashboard_metrics(token),
        fetch_balance(token),
    )


@st.cache_data(ttl=60)
def load_charts_data(token):
    return fetch_dashboard_charts(token)


@st.cache_data(ttl=60)
def load_activity_data(token):
    return fetch_dashboard_activity(token)


user, metrics, balance = load_core_metrics(jwt)

if not user:
    st.session_state.clear()
    st.switch_page("app.py")

credits = (balance or {}).get("credits", metrics.get("credits", 0))
user_for_shell = {**user, "credits": credits}

render_sidebar(active="dashboard", user=user_for_shell)
render_topbar(
    icon="dashboard",
    title="Dashboard",
    subtitle="",
    user=user_for_shell,
    search_placeholder="Search",
)

today_label = datetime.date.today().strftime("%B %Y")
st.markdown(f"""
<div class="nova-page-header">
  <h1 class="nova-page-title">Workspace overview</h1>
  <span class="nova-page-meta">{today_label}</span>
</div>
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)
with col1:
    render_metric_card_icon("credits", credits, "Credits left", "100 monthly allowance")
with col2:
    render_metric_card_icon("chat", metrics.get("conversations", 0), "Conversations", "Across all agents")
with col3:
    render_metric_card_icon("messages", metrics.get("messages", 0), "Messages sent", "Prompts & responses")
with col4:
    render_metric_card_icon("files", metrics.get("files", 0), "Files processed", "Indexed for RAG")

st.markdown("<div class='dashboard-section-title'>Agents</div>", unsafe_allow_html=True)

top_agents = [
    ("AI Chat", "Conversational assistant with streaming responses", "chat", "pages/chat.py"),
    ("Coding Agent", "Generate, debug, and review code with artifact preview", "coding", "pages/coding.py"),
    ("Search Agent", "Live web lookup with inline source citations", "search", "pages/search.py"),
]
bottom_agents = [
    ("RAG Assistant", "Index PDFs and ask questions against document chunks", "rag", "pages/rag.py"),
    ("Image Generator", "Create images from text prompts with gallery history", "images", "pages/images.py"),
]

row1 = st.columns(3)
for idx, (name_a, desc, icon_name, page) in enumerate(top_agents):
    with row1[idx]:
        render_agent_card_nav(name_a, desc, icon_name, page)

row2 = st.columns(2)
for idx, (name_a, desc, icon_name, page) in enumerate(bottom_agents):
    with row2[idx]:
        render_agent_card_nav(name_a, desc, icon_name, page)

st.markdown("<div class='dashboard-section-title'>Usage and recent activity</div>", unsafe_allow_html=True)

chart_col, activity_col = st.columns([2, 1])

with chart_col:
    with st.container(border=True):
        st.markdown("<div class='nova-panel-title'>Credits usage (30 days)</div>", unsafe_allow_html=True)
        with st.spinner("Loading usage..."):
            charts = load_charts_data(jwt)
            render_usage_chart((charts or {}).get("usage"))

AGENT_LABELS = {
    "chat": "AI Chat",
    "coding": "Coding Agent",
    "search": "Search Agent",
    "rag": "RAG Assistant",
    "images": "Image Generator",
}

with activity_col:
    with st.container(border=True):
        st.markdown("<div class='nova-panel-title'>Recent activity</div>", unsafe_allow_html=True)
        with st.spinner("Loading activity..."):
            activity = load_activity_data(jwt)
            if not activity:
                st.markdown(
                    "<div style='color: var(--text-muted); font-size: 13px; padding: 12px 0;'>No recent activity yet</div>",
                    unsafe_allow_html=True,
                )
            else:
                for item in activity[:6]:
                    raw_title = (item.get("title") or "Untitled").strip()
                    if len(raw_title) >= 32 and raw_title.count("-") >= 4 and " " not in raw_title:
                        display_title = f"Indexed PDF ({raw_title[:8]})"
                    elif raw_title in (".", ""):
                        display_title = "Prompt run"
                    else:
                        display_title = raw_title
                    agent_label = AGENT_LABELS.get(item.get("agent_type"), item.get("agent_type") or "Agent")
                    date_str = (item.get("created_at") or "")[:10]
                    st.markdown(f"""
<div class='activity-item'>
  <div class='activity-main'>
    <div class='activity-title'>{html.escape(display_title)}</div>
    <div class='activity-meta'>{html.escape(agent_label)}</div>
  </div>
  <div class='activity-date'>{html.escape(date_str)}</div>
</div>
                    """, unsafe_allow_html=True)
