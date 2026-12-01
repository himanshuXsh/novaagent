import html

import streamlit as st

from frontend.components.icons import lucide, nova_brand_html

NAV_ITEMS = [
    {"key": "dashboard", "label": "Dashboard", "mat": ":material/dashboard:", "lucide": "dashboard", "page": "pages/dashboard.py"},
    {"key": "chat", "label": "AI Chat", "mat": ":material/chat_bubble_outline:", "lucide": "chat", "page": "pages/chat.py"},
    {"key": "coding", "label": "Coding Agent", "mat": ":material/code:", "lucide": "coding", "page": "pages/coding.py"},
    {"key": "search", "label": "Search Agent", "mat": ":material/search:", "lucide": "search", "page": "pages/search.py"},
    {"key": "rag", "label": "RAG Assistant", "mat": ":material/menu_book:", "lucide": "rag", "page": "pages/rag.py"},
    {"key": "images", "label": "Image Generator", "mat": ":material/image:", "lucide": "images", "page": "pages/images.py"},
    {"key": "settings", "label": "Settings", "mat": ":material/settings:", "lucide": "settings", "page": "pages/settings.py"},
]


def render_sidebar(active: str, user: dict = None, sessions: list = None,
                    on_new_label: str = None, active_session_id: str = None):
    """Render persistent left navigation used on every authenticated page."""
    with st.sidebar:
        st.markdown(
            f'<div class="nova-sidebar-header">{nova_brand_html(compact=True)}</div>',
            unsafe_allow_html=True,
        )

        for item in NAV_ITEMS:
            is_active = item["key"] == active
            clicked = st.sidebar.button(
                item["label"],
                icon=item["mat"],
                key=f"nav_{item['key']}",
                use_container_width=True,
                type="primary" if is_active else "secondary",
            )
            if clicked and not is_active:
                target_key = item["key"]
                st.session_state[f"{target_key}_conv_id"] = None
                st.session_state[f"{target_key}_messages"] = []
                if target_key == "coding":
                    st.session_state["current_artifact"] = None
                st.switch_page(item["page"])

        if sessions is not None:
            st.markdown("<div class='nova-sidebar-divider'></div>", unsafe_allow_html=True)
            if on_new_label:
                if st.sidebar.button(on_new_label, icon=":material/add:", key=f"new_session_{active}", use_container_width=True, type="secondary"):
                    st.session_state[f"{active}_conv_id"] = None
                    st.session_state[f"{active}_messages"] = []
                    if active == "coding":
                        st.session_state["current_artifact"] = None
                    st.rerun()

            st.markdown("<div class='nova-sidebar-section-title'>Recent</div>", unsafe_allow_html=True)
            if not sessions:
                st.markdown("<div class='nova-sidebar-empty'>No sessions yet</div>", unsafe_allow_html=True)
            for s in sessions[:6]:
                label = s.get("title") or "Untitled"
                is_sel = s.get("id") == active_session_id
                if st.sidebar.button(
                    label,
                    key=f"sess_{active}_{s.get('id')}",
                    use_container_width=True,
                    type="primary" if is_sel else "secondary",
                ):
                    st.session_state[f"{active}_conv_id"] = s.get("id")
                    st.session_state[f"{active}_messages"] = None
                    if active == "coding":
                        st.session_state["current_artifact"] = None
                    st.rerun()

        st.markdown("<div class='nova-sidebar-spacer'></div>", unsafe_allow_html=True)

        if user:
            raw_name = user.get("name") or "User"
            name = html.escape(raw_name)
            email = html.escape(user.get("email", ""))
            initial = html.escape(raw_name[0].upper()) if raw_name else "U"
            st.markdown(f"""
<div class="nova-user-card">
  <div class="nova-user-avatar">{initial}</div>
  <div class="nova-user-meta">
    <div class="nova-user-name">{name}</div>
    <div class="nova-user-email">{email}</div>
  </div>
</div>
            """, unsafe_allow_html=True)

        credits = (user or {}).get("credits")
        if credits is not None:
            pct = max(0, min(100, int(credits)))
            st.markdown(f"""
<div class="nova-credits-card">
  <div class="nova-credits-row">
    <span class="nova-credits-label">Credits remaining</span>
    <span class="nova-credits-value">{credits}</span>
  </div>
  <div class="nova-progress-track"><div class="nova-progress-fill" style="width: {pct}%;"></div></div>
</div>
            """, unsafe_allow_html=True)

        st.markdown(
            '<div class="nova-version-footer"><span class="nova-status-dot live"></span><span>v2.0 · Operational</span></div>',
            unsafe_allow_html=True,
        )


def render_topbar(icon: str, title: str, subtitle: str = "", user: dict = None, search_placeholder: str = None):
    """Top bar with page icon/title on the left and credit counter + account menu on the right."""
    left, right = st.columns([3, 2])

    with left:
        if search_placeholder:
            search_query = st.text_input("Search", placeholder=search_placeholder, label_visibility="collapsed", key="dashboard_search")
            if search_query:
                from frontend.utils.api_client import search_dashboard
                jwt = st.session_state.get("jwt", "")
                with st.spinner("Searching..."):
                    results = search_dashboard(jwt, search_query)

                with st.container(border=True):
                    if not results:
                        st.markdown(
                            "<div style='padding:12px; color: var(--text-secondary); font-size:13px;'>No matching conversations or documents</div>",
                            unsafe_allow_html=True,
                        )
                    else:
                        st.markdown("<div class='nova-panel-title'>Search results</div>", unsafe_allow_html=True)
                        for r in results:
                            r_icon = lucide("chat" if r["type"] == "conversation" else "files", 14)
                            r_title = html.escape(r.get("title") or "Untitled")
                            r_type = html.escape(r.get("agent_type") or "")
                            st.markdown(
                                f"<div style='display:flex;align-items:center;gap:8px;padding:4px 0;font-size:13px;'>"
                                f"<span style='color:var(--text-muted);display:inline-flex;'>{r_icon}</span>"
                                f"<span style='color:var(--text-primary);font-weight:500;'>{r_title}</span>"
                                f"<span style='color:var(--text-muted);font-family:var(--font-mono);font-size:12px;'>{r_type}</span>"
                                f"</div>",
                                unsafe_allow_html=True,
                            )
        else:
            svg_icon = lucide(icon, 18) if icon in ("dashboard", "chat", "coding", "search", "rag", "images", "settings", "billing", "files") else lucide("dashboard", 18)
            safe_title = html.escape(title)
            safe_sub = html.escape(subtitle)
            sub_html = f'<div class="nova-topbar-subheading">{safe_sub}</div>' if safe_sub else ""
            st.markdown(f"""
<div class="nova-topbar-title">
  <div class="nova-topbar-icon">{svg_icon}</div>
  <div>
    <div class="nova-topbar-heading">{safe_title}</div>
    {sub_html}
  </div>
</div>
            """, unsafe_allow_html=True)

    with right:
        credits = (user or {}).get("credits", "—")
        name = (user or {}).get("name") or "Account"

        c1, c2 = st.columns([1.2, 1.3])
        with c1:
            st.markdown(
                f"<div class='nova-topbar-right'><div class='nova-credit-meta'><span class='nova-status-dot'></span><strong>{credits}</strong><span>credits</span></div></div>",
                unsafe_allow_html=True,
            )
        with c2, st.popover(name, icon=":material/person:", use_container_width=True):
            if st.button("Settings", icon=":material/settings:", use_container_width=True):
                st.switch_page("pages/settings.py")
            if st.button("Billing", icon=":material/credit_card:", use_container_width=True):
                st.switch_page("pages/billing.py")
            st.divider()
            if st.button("Sign out", icon=":material/logout:", type="primary", use_container_width=True):
                st.session_state.clear()
                st.switch_page("pages/login.py")
