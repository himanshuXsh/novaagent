import os

import streamlit as st
from dotenv import load_dotenv

from frontend.components.icons import nova_brand_html
from frontend.utils.api_client import get_dev_login_url, get_google_login_url
from frontend.utils.css_loader import load_all_css

load_dotenv()
load_all_css()

st.set_page_config(page_title="NovaAgent — Sign in", page_icon="N", layout="wide")

# Dummy sidebar prevents Streamlit from destroying the sidebar container across page switches
with st.sidebar:
    st.empty()

st.markdown("""<div id="login-page-marker"></div>
<style>
html, body, .stApp {
  overflow: hidden !important;
  height: 100vh !important;
  margin: 0 !important;
  padding: 0 !important;
}
.block-container {
  padding: 0 !important;
  max-width: 100% !important;
}
div[data-testid="stSidebarNav"] { display: none !important; }
</style>""", unsafe_allow_html=True)

if "jwt" in st.session_state:
    st.switch_page("pages/dashboard.py")

login_url = get_google_login_url()

IS_DEV_ENV = os.getenv("ENVIRONMENT", "production").lower() == "development"
dev_login_url = get_dev_login_url() if IS_DEV_ENV else None
show_dev_login = IS_DEV_ENV and bool(dev_login_url)

dev_login_html = ""
if show_dev_login:
    dev_login_html = (
        f'<a href="{dev_login_url}" target="_self" style="text-decoration:none; display:block; margin-top:10px;">'
        '<button class="btn-google btn-dev">Dev login</button>'
        '</a>'
    )

# Keep HTML flush-left (no 4-space indentation) so Streamlit Markdown never turns tags into <pre><code> blocks.
login_html = (
    '<div class="login-split">'
    '<div class="login-left">'
    '<div>'
    f'{nova_brand_html(compact=False)}'
    '<h1 class="login-brand-title">One workbench for chat, code, search, and documents</h1>'
    '<p class="login-brand-subtitle">Switch between five purpose-built agents without losing context, history, or citations.</p>'
    '</div>'
    '<div class="login-preview">'
    '<div class="login-preview-bar">'
    '<span class="login-preview-agent"><span class="nova-status-dot live"></span>Coding Agent</span>'
    '<span>artifact · python</span>'
    '</div>'
    '<div class="login-preview-prompt">Write a recursive factorial function with type annotations and base-case validation.</div>'
    '<div class="login-preview-code">'
    '<span class="tok-k">def</span> factorial(n: int) -&gt; int:<br>'
    '&nbsp;&nbsp;&nbsp;&nbsp;<span class="tok-k">if</span> n &lt; 0:<br>'
    '&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span class="tok-k">raise</span> ValueError(<span class="tok-s">"n must be non-negative"</span>)<br>'
    '&nbsp;&nbsp;&nbsp;&nbsp;<span class="tok-k">return</span> 1 <span class="tok-k">if</span> n &lt;= 1 <span class="tok-k">else</span> n * factorial(n - 1)'
    '</div>'
    '<div class="login-preview-meta">'
    '<span>Groq LPU · 1.4s</span>'
    '<span>Saved to workspace</span>'
    '</div>'
    '</div>'
    '<div class="login-left-footer">© 2026 NovaAgent</div>'
    '</div>'
    '<div class="login-right">'
    '<div class="login-card">'
    '<div class="login-title">Sign in to NovaAgent</div>'
    '<div class="login-subtitle">Use your Google account to open your workspace</div>'
    f'<a href="{login_url}" target="_self" style="text-decoration:none; display:block;">'
    '<button class="btn-google">'
    '<img src="https://www.gstatic.com/firebasejs/ui/2.0.0/images/auth/google.svg" class="google-icon" />'
    'Continue with Google'
    '</button>'
    '</a>'
    f'{dev_login_html}'
    '<div class="login-card-note">New accounts receive 100 starter credits across all agents.</div>'
    '</div>'
    '</div>'
    '</div>'
)

st.markdown(login_html, unsafe_allow_html=True)
