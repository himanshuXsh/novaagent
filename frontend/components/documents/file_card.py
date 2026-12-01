import html

import streamlit as st

from frontend.components.icons import lucide
from frontend.utils.api_client import API_BASE_URL


def render_file_card(file_data):
    if not file_data:
        return

    svg = lucide("files", 18)
    download_url = f"{API_BASE_URL}/agents/documents/download/{file_data['id']}"
    title = html.escape(file_data.get("title", "Document"))
    filename = html.escape(file_data.get("filename", ""))

    st.markdown(f"""
<div class="file-card">
  <div class="file-icon">{svg}</div>
  <div class="file-details">
    <div class="file-title">{title}</div>
    <div class="file-meta">{filename}</div>
  </div>
  <a href="{download_url}" target="_blank" class="file-download-btn">Download</a>
</div>
    """, unsafe_allow_html=True)
