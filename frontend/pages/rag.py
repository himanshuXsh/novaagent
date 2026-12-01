import html
import os
import tempfile

import streamlit as st

st.set_page_config(layout="wide", initial_sidebar_state="expanded")

from frontend.components.icons import lucide
from frontend.components.layout.shell import render_sidebar, render_topbar
from frontend.utils.api_client import (
    fetch_balance,
    fetch_rag_documents,
    fetch_user_profile,
    query_rag_document,
    upload_rag_document,
)
from frontend.utils.css_loader import load_all_css

load_all_css()

AGENT_KEY = "rag"

if "jwt" not in st.session_state:
    st.switch_page("app.py")

jwt = st.session_state["jwt"]
user = fetch_user_profile(jwt)

if not user:
    st.session_state.clear()
    st.switch_page("app.py")

balance = fetch_balance(jwt) or {}
user_for_shell = {**user, "credits": balance.get("credits")}

render_sidebar(active=AGENT_KEY, user=user_for_shell)
render_topbar(icon="rag", title="RAG Assistant", subtitle="Index PDF documents and query grounded excerpts", user=user_for_shell)
st.markdown("<div class='nova-page-header-spacer'></div>", unsafe_allow_html=True)

if "active_rag_doc" not in st.session_state:
    st.session_state["active_rag_doc"] = None
if "rag_answers" not in st.session_state:
    st.session_state["rag_answers"] = []

col1, col2 = st.columns([1, 1.4])

with col1:
    with st.container(border=True):
        st.markdown("<div class='nova-panel-title'>Upload PDF</div>", unsafe_allow_html=True)
        uploaded_file = st.file_uploader("Upload PDF", type="pdf", label_visibility="collapsed")
        if uploaded_file is not None:
            if st.button("Process document", type="primary", use_container_width=True):
                with st.spinner("Extracting and indexing..."):
                    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                        tmp.write(uploaded_file.getvalue())
                        tmp_path = tmp.name

                    res = upload_rag_document(jwt, tmp_path, uploaded_file.name)
                    os.unlink(tmp_path)

                    if res and "error" in res:
                        st.error(res["error"])
                    elif res:
                        st.success("Document indexed.")
                        fetch_rag_documents.clear()
                        st.session_state["active_rag_doc"] = res
                    else:
                        st.error("Upload failed due to an unknown error.")

    with st.container(border=True):
        st.markdown("<div class='nova-panel-title'>Indexed documents</div>", unsafe_allow_html=True)
        docs = fetch_rag_documents(jwt) or []
        if not docs:
            st.markdown("<div style='color: var(--text-muted); font-size: 13px;'>No documents indexed yet</div>", unsafe_allow_html=True)
        else:
            file_svg = lucide("files", 15)
            for d in docs:
                is_active = st.session_state.get("active_rag_doc") and st.session_state["active_rag_doc"].get("document_id") == d.get("document_id")
                fname = html.escape(d.get("filename") or "Document.pdf")
                active_cls = " active" if is_active else ""
                dot_html = '<span class="nova-status-dot live"></span>' if is_active else ""
                st.markdown(f"""
<div class="rag-doc-item{active_cls}">
  <span style="color:var(--text-secondary);display:inline-flex;">{file_svg}</span>
  <span style="flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">{fname}</span>
  {dot_html}
</div>
                """, unsafe_allow_html=True)
                if not is_active:
                    if st.button("Select document", key=f"use_{d.get('document_id')}", use_container_width=True):
                        st.session_state["active_rag_doc"] = d
                        st.rerun()

with col2:
    with st.container(border=True):
        st.markdown("<div class='nova-panel-title'>Query document</div>", unsafe_allow_html=True)

        if not st.session_state.get("active_rag_doc"):
            st.markdown(
                "<div style='color: var(--text-muted); font-size: 13px; padding: 12px 0;'>Upload or select an indexed PDF on the left to begin querying</div>",
                unsafe_allow_html=True,
            )
        else:
            doc = st.session_state["active_rag_doc"]
            fname = html.escape(doc.get("filename") or "")
            st.markdown(
                f"<div style='font-size:13px; color: var(--text-secondary); margin-bottom:12px;'>Active file: <span style='color: var(--text-primary); font-weight:500;'>{fname}</span></div>",
                unsafe_allow_html=True,
            )

            query = st.chat_input("Ask a question about this document")
            if query:
                with st.spinner("Retrieving relevant passages..."):
                    res = query_rag_document(jwt, doc["document_id"], query)
                    if res and "error" in res:
                        st.error(res["error"])
                    elif res:
                        st.session_state["rag_answers"].insert(0, {"q": query, "a": res.get("answer")})
                    else:
                        st.error("Failed to query document.")

            for item in st.session_state["rag_answers"]:
                q_safe = html.escape(item.get("q") or "")
                a_safe = html.escape(item.get("a") or "").replace("\n", "<br>")
                st.markdown(f"""
<div class="rag-answer-card">
  <div class="rag-answer-q">{q_safe}</div>
  <div class="rag-answer-a">{a_safe}</div>
</div>
                """, unsafe_allow_html=True)
