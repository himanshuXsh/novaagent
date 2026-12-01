import time

import streamlit as st

st.set_page_config(layout="wide", initial_sidebar_state="expanded")

from frontend.components.layout.shell import render_sidebar, render_topbar
from frontend.utils.api_client import (
    fetch_balance,
    fetch_user_profile,
    update_user_profile,
)
from frontend.utils.css_loader import load_all_css

load_all_css()


def render_settings():
    if "jwt" not in st.session_state:
        st.switch_page("app.py")

    jwt = st.session_state["jwt"]
    user = fetch_user_profile(jwt)

    if not user:
        st.session_state.clear()
        st.switch_page("app.py")

    balance = fetch_balance(jwt) or {}
    user_for_shell = {**user, "credits": balance.get("credits")}

    render_sidebar(active="settings", user=user_for_shell)
    render_topbar(icon="settings", title="Settings", subtitle="Account profile, notifications, and security", user=user_for_shell)
    st.markdown("<div class='nova-page-header-spacer'></div>", unsafe_allow_html=True)

    if "settings_tab" not in st.session_state:
        st.session_state.settings_tab = "Profile"

    tabs = ["Profile", "API Keys", "Notifications", "Security", "Danger Zone"]
    col1, col2 = st.columns([1, 3], gap="large")

    with col1:
        for tab in tabs:
            is_active = st.session_state.settings_tab == tab
            if st.button(
                tab,
                key=f"tab_{tab}",
                use_container_width=True,
                type="primary" if is_active else "secondary",
            ):
                st.session_state.settings_tab = tab
                st.rerun()

    with col2:
        with st.container(border=True):
            if st.session_state.settings_tab == "Profile":
                st.markdown("<div class='settings-content-title'>Profile settings</div>", unsafe_allow_html=True)

                with st.form("profile_form"):
                    st.markdown("<label class='settings-field-label'>Full name</label>", unsafe_allow_html=True)
                    name_input = st.text_input("Name", value=user.get("name", ""), label_visibility="collapsed")

                    st.markdown("<label class='settings-field-label' style='margin-top:16px;'>Email address</label>", unsafe_allow_html=True)
                    st.text_input("Email", value=user.get("email", ""), disabled=True, label_visibility="collapsed")
                    st.markdown("<div class='settings-helper' style='margin-top:6px;'>Managed through your Google account</div>", unsafe_allow_html=True)

                    submit = st.form_submit_button("Save changes", type="primary")

                    if submit:
                        if name_input and name_input != user.get("name"):
                            result = update_user_profile(jwt, name_input)
                            if result:
                                st.success("Profile updated.")
                                time.sleep(0.5)
                                st.rerun()
                            else:
                                st.error("Failed to update profile.")
                        else:
                            st.info("No changes to save.")

            elif st.session_state.settings_tab == "API Keys":
                st.markdown("<div class='settings-content-title'>API keys</div><div class='settings-helper'>Programmatic API key management is reserved for team workspaces</div>", unsafe_allow_html=True)
                st.button("Generate key", type="secondary", disabled=True)

            elif st.session_state.settings_tab == "Notifications":
                st.markdown("<div class='settings-content-title'>Notifications</div><div class='settings-helper'>Choose which workspace updates you receive</div>", unsafe_allow_html=True)
                st.checkbox("Email me when a long agent run finishes", value=True)
                st.checkbox("Send weekly usage summary", value=False)

            elif st.session_state.settings_tab == "Security":
                st.markdown("<div class='settings-content-title'>Security</div><div class='settings-helper'>Active session authentication</div>", unsafe_allow_html=True)
                st.info("Authenticated via Google OAuth2 with server-backed Redis sessions.")

            elif st.session_state.settings_tab == "Danger Zone":
                st.markdown("<div class='settings-content-title' style='color: var(--danger);'>Delete account</div><div class='settings-helper'>Permanent deletion removes your conversations, artifacts, and indexed documents</div>", unsafe_allow_html=True)
                confirm = st.checkbox("I understand this permanently deletes all workspace data")
                st.button("Delete account", type="primary", disabled=not confirm)


render_settings()
