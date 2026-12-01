import json
import os

import requests
import streamlit as st
from sseclient import SSEClient

st.set_page_config(layout="wide", initial_sidebar_state="expanded")

from frontend.components.layout.shell import render_sidebar, render_topbar
from frontend.components.search.result_card import render_result_card
from frontend.utils.api_client import fetch_balance, fetch_conversations, fetch_messages, fetch_user_profile
from frontend.utils.css_loader import load_all_css

load_all_css()


def render_search():
    if "jwt" not in st.session_state:
        st.switch_page("app.py")

    jwt = st.session_state["jwt"]
    user = fetch_user_profile(jwt)

    if not user:
        st.session_state.clear()
        st.switch_page("app.py")

    balance = fetch_balance(jwt) or {}
    user_for_shell = {**user, "credits": balance.get("credits")}
    conversations = fetch_conversations(jwt, agent_type="search")

    if "search_conv_id" not in st.session_state:
        st.session_state["search_conv_id"] = None

    if "search_result" not in st.session_state:
        st.session_state["search_result"] = None

    if st.session_state["search_conv_id"] and not st.session_state["search_result"]:
        msgs = fetch_messages(jwt, st.session_state["search_conv_id"])
        assistant_msg = next((m for m in reversed(msgs) if m["role"] == "assistant"), None)
        if assistant_msg:
            try:
                st.session_state["search_result"] = json.loads(assistant_msg["content"])
            except Exception:
                pass

    render_sidebar(
        active="search",
        user=user_for_shell,
        sessions=conversations,
        on_new_label="New search",
        active_session_id=st.session_state["search_conv_id"],
    )
    render_topbar(icon="search", title="Search Agent", subtitle="Live web retrieval with cited synthesis", user=user_for_shell)
    st.markdown("<div class='nova-page-header-spacer'></div>", unsafe_allow_html=True)

    query = st.chat_input("Search the web")

    if query:
        st.session_state["search_result"] = {"sources": [], "images": [], "answer": ""}
        with st.spinner("Searching and synthesizing..."):
            API_BASE_URL = os.environ.get("API_BASE_URL", "http://localhost:8000/api/v1")
            url = f"{API_BASE_URL}/agents/search"
            headers = {"Authorization": f"Bearer {jwt}", "Content-Type": "application/json"}

            try:
                response = requests.post(url, headers=headers, json={"query": query}, stream=True, timeout=30)
                if response.status_code == 200:
                    client = SSEClient(response)

                    st.markdown("<div class='nova-panel-title'>Sources</div>", unsafe_allow_html=True)
                    sources_placeholder = st.empty()
                    st.markdown("<div class='nova-panel-title' style='margin-top:16px;'>Answer</div>", unsafe_allow_html=True)
                    answer_placeholder = st.empty()

                    full_answer = ""
                    for event in client.events():
                        if event.event == "metadata":
                            try:
                                data = json.loads(event.data)
                                st.session_state["search_result"]["sources"] = data.get("sources", [])
                                st.session_state["search_result"]["images"] = data.get("images", [])
                                sources_placeholder.write([s["title"] for s in st.session_state["search_result"]["sources"]])
                            except Exception:
                                pass
                        elif event.event == "message":
                            try:
                                data = json.loads(event.data)
                                full_answer += data.get("content", "")
                                answer_placeholder.markdown(full_answer + "▌")
                            except Exception:
                                pass
                        elif event.event == "done":
                            answer_placeholder.markdown(full_answer)
                            st.session_state["search_result"]["answer"] = full_answer
                            break

                    st.rerun()
                else:
                    st.error(f"Search failed: {response.status_code}")
            except Exception as e:
                st.error(f"Search failed: {e!s}")

    if st.session_state["search_result"]:
        render_result_card(st.session_state["search_result"])
    elif not query:
        with st.container(border=True):
            st.markdown(
                "<div style='text-align:center; color:var(--text-muted); padding: 48px 16px; font-size:14px;'>Enter a question below to search live sources and inspect citations</div>",
                unsafe_allow_html=True,
            )


render_search()
