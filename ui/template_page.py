"""Choose a layout and frame before opening the camera."""

from io import BytesIO

import streamlit as st

from config.settings import FRAME_MAP, LAYOUT_MAP, STAGE_CAPTURE
from core.compositor import compose_preview_strip
from core.session import get_frame, get_layout, set_frame, set_layout, set_stage


_FRAME_GROUPS = {
    "Classic": ("classic", "film", "vintage", "gold_foil", "black_gold"),
    "Playful": (
        "pink_heart", "garden", "cherry_blossom", "sakura", "lavender",
        "pastel_dream", "rose_gold", "mint_fresh",
    ),
    "Scenic": ("blue_sky", "ocean", "ice", "autumn", "warm_sunset"),
    "After dark": ("neon", "midnight", "galaxy", "electric", "purple_rain"),
}


@st.cache_data(show_spinner=False, max_entries=64)
def _frame_preview(frame_key: str, layout_key: str) -> bytes:
    preview = compose_preview_strip(FRAME_MAP[frame_key], layout=LAYOUT_MAP[layout_key])
    preview.thumbnail((560, 550))
    with BytesIO() as buffer:
        preview.save(buffer, format="JPEG", quality=92)
        return buffer.getvalue()


def _layout_label(key: str) -> str:
    layout = LAYOUT_MAP[key]
    return f"{layout.label} · {layout.total} photos"


def render():
    active_frame = get_frame()
    groups = tuple(_FRAME_GROUPS)
    active_group = next(
        (group for group, frames in _FRAME_GROUPS.items() if active_frame in frames),
        groups[0],
    )

    controls, preview = st.columns([4, 6], gap="large")
    with controls:
        st.header("Set up your strip")
        layout_keys = tuple(LAYOUT_MAP)
        layout_key = st.selectbox(
            "Layout", layout_keys, index=layout_keys.index(get_layout().key),
            format_func=_layout_label, key="setup_layout",
        )
        set_layout(layout_key)

        group = st.selectbox(
            "Frame collection", groups, index=groups.index(active_group),
            key="setup_collection",
        )
        frames = _FRAME_GROUPS[group]
        frame_key = st.selectbox(
            "Frame", frames, index=frames.index(active_frame) if active_frame in frames else 0,
            format_func=lambda key: FRAME_MAP[key].label, key=f"setup_frame_{group}",
        )
        set_frame(frame_key)

        if st.button("Start camera", type="primary", use_container_width=True):
            set_stage(STAGE_CAPTURE)
            st.rerun()

    with preview:
        with st.container(border=True, key="setup_preview"):
            st.subheader("Frame preview")
            st.image(_frame_preview(frame_key, layout_key))
            st.caption(f"{FRAME_MAP[frame_key].label} · {_layout_label(layout_key)}")
