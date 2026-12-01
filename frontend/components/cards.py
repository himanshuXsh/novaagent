import html

import streamlit as st

from frontend.components.icons import lucide


def render_metric_card_icon(icon_name, value, label, delta=None, bg=None):
    """Render a clean tabular stat card with a muted Lucide icon."""
    svg = lucide(icon_name, 16)
    safe_label = html.escape(str(label))
    delta_html = f"<div class='nova-stat-delta'>{html.escape(str(delta))}</div>" if delta else ""
    st.markdown(f"""
<div class="nova-stat-card">
  <div class="nova-stat-head">
    <span>{safe_label}</span>
    <span>{svg}</span>
  </div>
  <div class="nova-stat-value">{value}</div>
  {delta_html}
</div>
    """, unsafe_allow_html=True)


def render_agent_card_nav(name, description, icon_name, page, bg=None):
    """Render a quiet agent launch card with aligned Lucide icon."""
    svg = lucide(icon_name, 18)
    safe_name = html.escape(name)
    safe_desc = html.escape(description)
    st.markdown(f"""
<div class="nova-agent-card">
  <div>
    <div class="nova-agent-card-top">
      <span class="nova-agent-card-icon">{svg}</span>
      <span class="nova-agent-card-name">{safe_name}</span>
    </div>
    <div class="nova-agent-card-desc">{safe_desc}</div>
  </div>
</div>
    """, unsafe_allow_html=True)
    if st.button("Open workspace", key=f"open_{page}", use_container_width=True):
        st.switch_page(page)
