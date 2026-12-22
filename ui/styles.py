"""Shared styling for the booth."""

import streamlit as st


GLOBAL_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&display=swap');

#MainMenu, footer { visibility: hidden; }

[data-testid="stMainBlockContainer"] {
    max-width: 66rem;
    padding-top: 3rem;
    padding-bottom: 4rem;
}

[data-testid="stMarkdownContainer"] .snap-title {
    color: #f5f2ec;
    font-family: 'DM Serif Display', Georgia, serif;
    font-size: 2.5rem;
    font-weight: 400;
    letter-spacing: -0.035em;
    line-height: 1.1;
    margin: 0;
    padding: 0;
}

[data-testid="stMarkdownContainer"] .snap-steps {
    display: flex;
    flex-wrap: wrap;
    gap: 0 1.5rem;
    list-style: none;
    margin: 0 0 1rem;
    padding: 0;
    border-bottom: 1px solid #35332f;
    color: #a4a198;
    font-size: 0.875rem;
}

.snap-steps li {
    padding: 0.25rem 0 0.65rem;
    border-bottom: 2px solid transparent;
}

.snap-steps li[aria-current="step"] {
    border-color: #e0ff60;
    color: #f5f2ec;
}

.snap-section {
    color: #f5f2ec;
    font-family: 'DM Serif Display', Georgia, serif;
    font-size: 1.5rem;
}

.photo-counter {
    color: #c3c0b7;
    font-size: 0.875rem;
    font-variant-numeric: tabular-nums;
}

.st-key-setup_preview [data-testid="stImage"] {
    display: flex;
    justify-content: center;
    width: 100%;
}

.st-key-setup_preview img {
    height: auto;
    max-height: 31rem;
    max-width: 100%;
    object-fit: contain;
    width: auto;
}

:is(button, [role="combobox"]):focus-visible {
    outline: 2px solid #e0ff60;
    outline-offset: 2px;
}

@media (max-width: 640px) {
    [data-testid="stMainBlockContainer"] {
        padding-top: 2.5rem;
    }

    .snap-steps li {
        padding-bottom: 0.5rem;
    }

    .st-key-setup_preview img {
        max-height: 25rem;
    }
}
</style>
"""


def inject_css():
    st.markdown(GLOBAL_CSS, unsafe_allow_html=True)
