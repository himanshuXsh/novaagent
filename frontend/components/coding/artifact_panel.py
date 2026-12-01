import html

import streamlit as st

from frontend.components.icons import lucide

PREVIEW_LANGUAGES = {"html", "html5", "css", "javascript", "js", "jsx", "react", "tsx", "typescript"}


def _build_preview_doc(language: str, code: str) -> str:
    lang = language.lower()
    if lang in ("html", "html5"):
        return code
    if lang == "css":
        return f"<html><body style='background:#fff;padding:16px;'><style>{code}</style><div>Preview uses placeholder markup — inspect your CSS rules against it.</div></body></html>"
    return f"""
<html>
<body style="background:#141415;color:#EDEDED;font-family:Inter,sans-serif;padding:16px;">
<div id="root"></div>
<script>
try {{
{code}
}} catch (e) {{
  document.body.innerHTML = '<pre style="color:#E5484D;">' + e + '</pre>';
}}
</script>
</body>
</html>
"""


def render_artifact_panel(artifact):
    with st.container(border=True):
        if not artifact:
            st.markdown(f"""
<div style='display:flex; flex-direction:column; justify-content:center; align-items:center; min-height:360px; color:var(--text-secondary); text-align:center; gap:8px;'>
  <span style='color:var(--text-muted);'>{lucide("coding", 24)}</span>
  <div style='font-size:14px; font-weight:500; color:var(--text-primary);'>No code artifact yet</div>
  <div style='font-size:13px; color:var(--text-muted);'>Ask the Coding Agent for a function, component, or script</div>
</div>
            """, unsafe_allow_html=True)
            return

        language = (artifact.get("language") or "text").lower()
        code = artifact.get("code", "")
        explanation = artifact.get("explanation", "")
        show_preview = language in PREVIEW_LANGUAGES

        st.markdown(f"""
<div class='artifact-header'>
  <div class='artifact-title'>
    <span style='color:var(--text-secondary);display:inline-flex;'>{lucide("coding", 16)}</span>
    <span>Generated code</span>
  </div>
  <div class='artifact-language-badge'>{html.escape(language.upper())}</div>
</div>
        """, unsafe_allow_html=True)

        tab_labels = ["Code", "Preview", "Explanation"] if show_preview else ["Code", "Explanation"]
        tabs = st.tabs(tab_labels)

        with tabs[0]:
            st.code(code, language=language if language != "html5" else "html")
            st.download_button(
                "Download snippet",
                icon=":material/download:",
                data=code,
                file_name=f"snippet.{_extension(language)}",
                use_container_width=True,
            )

        if show_preview:
            with tabs[1]:
                st.components.v1.html(_build_preview_doc(language, code), height=500, scrolling=True)
            with tabs[2]:
                st.markdown(explanation or "_No explanation provided for this snippet._")
        else:
            with tabs[1]:
                st.markdown(explanation or "_No explanation provided for this snippet._")


def _extension(language):
    return {
        "python": "py", "sql": "sql", "shell": "sh", "bash": "sh", "markdown": "md",
        "html": "html", "html5": "html", "css": "css", "javascript": "js", "js": "js",
        "jsx": "jsx", "react": "jsx", "tsx": "tsx", "typescript": "ts",
    }.get(language, "txt")
