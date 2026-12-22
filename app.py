"""SnapBooth's Streamlit entry point."""

import streamlit as st

from config.settings import (
    STAGE_TEMPLATE, STAGE_CAPTURE, STAGE_PREVIEW, STAGE_DOWNLOAD,
)
from core.session import get_stage, init_session, reset_session
from ui import camera_page, download_page, preview_page, template_page
from ui.styles import inject_css


st.set_page_config(
    page_title="SnapBooth",
    page_icon="📸",
    layout="centered",
    initial_sidebar_state="collapsed",
)
init_session()
inject_css()

st.markdown('<h1 class="snap-title">SnapBooth</h1>', unsafe_allow_html=True)

stages = [
    (STAGE_TEMPLATE, "Frame", template_page.render),
    (STAGE_CAPTURE, "Shoot", camera_page.render),
    (STAGE_PREVIEW, "Preview", preview_page.render),
    (STAGE_DOWNLOAD, "Download", download_page.render),
]
current_stage = get_stage()
steps = []
for key, label, _ in stages:
    current = ' aria-current="step"' if key == current_stage else ""
    steps.append(f"<li{current}>{label}</li>")

st.markdown(
    '<nav aria-label="Photobooth progress">'
    f'<ol class="snap-steps" role="list">{"".join(steps)}</ol></nav>',
    unsafe_allow_html=True,
)
for key, _, render in stages:
    if key == current_stage:
        render()
        break
else:
    reset_session()
    st.rerun()
