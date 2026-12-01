import datetime
import html

import streamlit as st

st.set_page_config(layout="wide", initial_sidebar_state="expanded")

from frontend.components.layout.shell import render_sidebar, render_topbar
from frontend.utils.api_client import (
    fetch_balance,
    fetch_transactions,
    fetch_user_profile,
)
from frontend.utils.css_loader import load_all_css

load_all_css()


def render_billing():
    if "jwt" not in st.session_state:
        st.switch_page("app.py")

    jwt = st.session_state["jwt"]
    user = fetch_user_profile(jwt)

    if not user:
        st.session_state.clear()
        st.switch_page("app.py")

    balance_data = fetch_balance(jwt)
    credits = balance_data.get("credits", 0) if balance_data else 0
    user_for_shell = {**user, "credits": credits}

    render_sidebar(active="billing", user=user_for_shell)
    render_topbar(icon="billing", title="Billing & Credits", subtitle="Credit balance, plan tiers, and transaction ledger", user=user_for_shell)
    st.markdown("<div class='nova-page-header-spacer'></div>", unsafe_allow_html=True)

    usage_pct = max(0, min(100, ((100 - credits) / 100) * 100))

    st.markdown(f"""
<div class="billing-balance-card">
  <div class="billing-balance-label">Current balance</div>
  <div class="billing-balance-figure">{credits}<span class="billing-balance-unit">credits remaining</span></div>
  <div class="billing-usage-bar">
    <div class="billing-usage-fill" style="width: {usage_pct}%"></div>
  </div>
  <div class="billing-reset-note">Monthly allowance resets in 14 days</div>
</div>
    """, unsafe_allow_html=True)

    st.markdown("<div class='billing-section-title'>Plans</div>", unsafe_allow_html=True)
    st.markdown("""
<div class="billing-plans-grid">
  <div class="billing-plan-card">
    <div class="billing-plan-name"><span>Free</span><span class="billing-plan-tag">Active</span></div>
    <div class="billing-plan-price">$0<span class="billing-plan-period"> / mo</span></div>
    <div class="billing-plan-desc">100 monthly credits across all five agents</div>
    <div class="billing-plan-status">Current plan</div>
  </div>

  <div class="billing-plan-card pro">
    <div class="billing-plan-name"><span>Pro</span><span class="billing-plan-tag">Recommended</span></div>
    <div class="billing-plan-price">$15<span class="billing-plan-period"> / mo</span></div>
    <div class="billing-plan-desc">1,000 monthly credits with priority throughput</div>
    <div class="billing-plan-status">Available via workspace upgrade</div>
  </div>

  <div class="billing-plan-card">
    <div class="billing-plan-name"><span>Enterprise</span></div>
    <div class="billing-plan-price">Custom</div>
    <div class="billing-plan-desc">Dedicated capacity and custom model routing</div>
    <div class="billing-plan-status">Contact team for provisioning</div>
  </div>
</div>
    """, unsafe_allow_html=True)

    st.markdown("<div class='billing-section-title'>Transaction history</div>", unsafe_allow_html=True)

    transactions = fetch_transactions(jwt)

    if not transactions:
        with st.container(border=True):
            st.markdown("<div style='color: var(--text-muted); font-size: 13px;'>No transactions recorded yet</div>", unsafe_allow_html=True)
    else:
        rows_html = []
        for tx in transactions:
            dt = datetime.datetime.fromisoformat(tx["created_at"]).strftime("%Y-%m-%d %H:%M")
            amount_cls = "negative" if tx["amount"] < 0 else "positive"
            sign = "+" if tx["amount"] > 0 else ""
            desc = html.escape(str(tx.get("description") or ""))
            agent = html.escape(str(tx.get("agent_type") or "—"))
            rows_html.append(
                f'<tr>'
                f'<td class="nova-num" style="color: var(--text-muted);">{dt}</td>'
                f'<td>{desc}</td>'
                f'<td style="color: var(--text-secondary);">{agent}</td>'
                f'<td class="billing-tx-num tx-amount {amount_cls}">{sign}{tx["amount"]}</td>'
                f'<td class="billing-tx-num">{tx["balance_after"]}</td>'
                f'</tr>'
            )

        table_html = (
            '<table class="billing-tx-table">'
            '<thead><tr>'
            '<th>Date</th><th>Description</th><th>Agent</th>'
            '<th class="billing-tx-num">Amount</th><th class="billing-tx-num">Balance</th>'
            '</tr></thead>'
            f'<tbody>{"".join(rows_html)}</tbody>'
            '</table>'
        )
        st.markdown(table_html, unsafe_allow_html=True)


render_billing()
