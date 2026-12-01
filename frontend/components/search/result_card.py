import html
import re

import streamlit as st


def render_result_card(result_data):
    if not result_data:
        return

    answer = result_data.get("answer", "")
    sources = result_data.get("sources", [])
    images = result_data.get("images", [])

    styled_answer = re.sub(
        r'\[(\d+)\]',
        r'<span class="source-badge" style="display:inline-flex; width:18px; height:18px; font-size:10px; margin-left:4px;">\1</span>',
        answer,
    )

    with st.container(border=True):
        st.markdown(f'<div class="search-answer-body">{styled_answer}</div>', unsafe_allow_html=True)

        if images:
            st.markdown("<div class='nova-panel-title' style='margin-top:20px;'>Images</div>", unsafe_allow_html=True)
            cols = st.columns(min(len(images), 4))
            for idx, img in enumerate(images[:4]):
                with cols[idx]:
                    thumb = html.escape(img.get("thumbnail_url") or "")
                    st.markdown(f"<img src='{thumb}' class='search-image' />", unsafe_allow_html=True)

        if sources:
            st.markdown("<div class='search-sources'>", unsafe_allow_html=True)
            st.markdown("<div class='nova-panel-title'>Sources</div>", unsafe_allow_html=True)
            for src in sources:
                src_id = html.escape(str(src.get("id", "")))
                src_url = html.escape(src.get("url", ""))
                src_title = html.escape(src.get("title", "Source"))
                short_url = html.escape((src.get("url") or "")[:64])
                st.markdown(f"""
<div class="source-item">
  <div class="source-badge">{src_id}</div>
  <div class="source-details">
    <a href="{src_url}" target="_blank" class="source-title">{src_title}</a>
    <span class="source-url">{short_url}</span>
  </div>
</div>
                """, unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)
