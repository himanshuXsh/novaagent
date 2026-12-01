import streamlit as st

st.set_page_config(layout="wide", initial_sidebar_state="expanded")

from frontend.components.icons import lucide
from frontend.components.layout.shell import render_sidebar, render_topbar
from frontend.utils.api_client import (
    delete_image,
    fetch_balance,
    fetch_conversations,
    fetch_images,
    fetch_user_profile,
    generate_image,
)
from frontend.utils.css_loader import load_all_css

load_all_css()


def render_images():
    if "jwt" not in st.session_state:
        st.switch_page("app.py")

    jwt = st.session_state["jwt"]
    user = fetch_user_profile(jwt)

    if not user:
        st.session_state.clear()
        st.switch_page("app.py")

    balance = fetch_balance(jwt) or {}
    user_for_shell = {**user, "credits": balance.get("credits")}
    conversations = fetch_conversations(jwt, agent_type="images")

    render_sidebar(
        active="images",
        user=user_for_shell,
        sessions=conversations,
        on_new_label="New image",
        active_session_id=None,
    )
    render_topbar(icon="images", title="Image Generator", subtitle="Text-to-image synthesis and gallery", user=user_for_shell)
    st.markdown("<div class='nova-page-header-spacer'></div>", unsafe_allow_html=True)

    with st.container(border=True):
        prompt = st.text_area(
            "Prompt",
            placeholder="Describe the scene, lighting, and subject",
            label_visibility="collapsed",
            height=108,
            max_chars=1000,
            key="image_prompt_input",
        )
        foot_l, foot_r = st.columns([4, 1.2])
        with foot_l:
            st.markdown(f"<div class='char-counter' style='text-align:left;'>{len(prompt) if prompt else 0} / 1000</div>", unsafe_allow_html=True)
        with foot_r:
            generate_clicked = st.button("Generate image", icon=":material/add_photo_alternate:", type="primary", use_container_width=True)

    if generate_clicked:
        if prompt and prompt.strip():
            with st.spinner("Generating image..."):
                res = generate_image(jwt, prompt.strip())
                if res and "error" in res:
                    st.error(res["error"])
                elif res:
                    st.success("Image generated.")
                    fetch_images.clear()
                else:
                    st.error("Failed to generate image.")
        else:
            st.warning("Enter a prompt before generating.")

    g_col1, g_col2 = st.columns([3.5, 1])
    with g_col1:
        st.markdown("<div class='gallery-header-title' style='margin-top:24px;'>Generated gallery</div>", unsafe_allow_html=True)
    with g_col2:
        sort_order = st.selectbox("Sort", ["Newest first", "Oldest first"], label_visibility="collapsed", key="sort_gallery")

    images = fetch_images(jwt) or []
    if sort_order == "Oldest first":
        images = list(reversed(images))

    if not images:
        svg = lucide("images", 24)
        st.markdown(f"""
<div class="empty-state" style="margin-top:12px;">
  <div class="empty-icon">{svg}</div>
  <div class="empty-title">No images generated yet</div>
  <div class="empty-subtitle">Enter a prompt above to generate your first image</div>
</div>
        """, unsafe_allow_html=True)
    else:
        cols = st.columns(3)
        for i, img in enumerate(images):
            url = img.get("url")
            p = img.get("prompt", "Generated image")
            art_id = img.get("id")

            with cols[i % 3]:
                with st.container(border=True):
                    if url:
                        st.image(url, use_container_width=True, caption=p[:56] + "..." if len(p) > 56 else p)
                    else:
                        st.warning("Image URL missing.")

                    st.link_button(
                        label="Download",
                        icon=":material/download:",
                        url=url if url else "https://example.com",
                        use_container_width=True,
                        disabled=not url,
                    )

                    col_btn1, col_btn2 = st.columns(2)
                    with col_btn1:
                        if st.button("Regenerate", icon=":material/refresh:", key=f"regen_{art_id}", use_container_width=True):
                            with st.spinner("Regenerating..."):
                                res = generate_image(jwt, p)
                                if res and "error" not in res:
                                    fetch_images.clear()
                                    st.rerun()
                                else:
                                    st.error("Failed to regenerate.")
                    with col_btn2:
                        if st.button("Delete", icon=":material/delete_outline:", key=f"del_{art_id}", type="secondary", use_container_width=True):
                            if delete_image(jwt, art_id):
                                fetch_images.clear()
                                st.rerun()
                            else:
                                st.error("Failed to delete.")


render_images()
