"""Shared navigation and footer for the public portfolio."""

import streamlit as st

LINKEDIN = "https://www.linkedin.com/in/xaviermoncayoresume26/"
PAGES = (
    ("app.py", "Home"),
    ("pages/My_Story.py", "About"),
    ("pages/Creative_Portfolio.py", "Portfolio"),
    ("pages/Contact.py", "Contact"),
)


def render_navigation():
    st.markdown(
        """
        <style>
        .stMain .stMainBlockContainer { padding-top:7.5rem; }
        .st-key-hub_nav {
            position:fixed; inset:3.5rem 0 auto; z-index:100;
            background:var(--background-color, #fff); border-bottom:1px solid #e5e2ee;
            padding:.5rem max(1rem, calc((100vw - 1050px) / 2));
        }
        :is(.st-key-hub_nav, .st-key-hub_footer, .st-key-hub_cta) [data-testid="stHorizontalBlock"] {
            justify-content:center; flex-wrap:wrap; gap:.45rem clamp(.35rem, 2vw, 1.5rem);
        }
        :is(.st-key-hub_nav, .st-key-hub_footer, .st-key-hub_cta) [data-testid="stColumn"] {
            flex:0 0 auto; width:auto; min-width:0;
        }
        :is(.st-key-hub_nav, .st-key-hub_footer) [data-testid="stHorizontalBlock"] {
            column-gap:clamp(.6rem, 2.6vw, 1.9rem);
        }
        .st-key-hub_nav [data-testid="stPageLink-NavLink"] { justify-content:center; }
        .hub-wordmark { color:#6450b4; font-size:1.21rem; font-weight:850; letter-spacing:.06em; }
        .hub-footer { border-top:1px solid #ded9ec; text-align:center; padding:2.6rem 1rem .75rem; }
        .hub-footer .hub-wordmark { font-size:2rem; }
        .hub-footer p { margin:.45rem 0; }
        .st-key-hub_footer [data-testid="stPageLink-NavLink"] { justify-content:center; }
        .st-key-hub_cta { background:#f6f4fc; border-radius:16px; padding:clamp(1.25rem,4vw,2.8rem); text-align:center; }
        .st-key-hub_cta h2 { padding-top:0; }
        .st-key-hub_cta [data-testid="stPageLink-NavLink"] {
            display:inline-flex; border:1px solid #6652b7; border-radius:8px;
            padding:.65rem 1rem; color:#453385;
        }
        .st-key-hub_cta [data-testid="stColumn"]:first-child [data-testid="stPageLink-NavLink"] {
            background:#5845ad; color:#fff;
        }
        .st-key-hub_cta [data-testid="stColumn"]:first-child [data-testid="stPageLink-NavLink"] p { color:#fff; }
        .stMain .stMainBlockContainer [id] { scroll-margin-top:8rem; }
        @media (max-width:600px) {
            .stMain .stMainBlockContainer { padding-top:8rem; }
            .st-key-hub_nav [data-testid="stPageLink-NavLink"] { padding-inline:.14rem; }
            .st-key-hub_nav [data-testid="stPageLink-NavLink"] p { font-size:.82rem; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    with st.container(key="hub_nav"):
        for column, (path, label) in zip(st.columns(4), PAGES):
            column.page_link(path, label=label)


def render_footer():
    with st.container(key="hub_footer"):
        st.markdown(
            """
            <footer class="hub-footer">
              <div class="hub-wordmark">MONCAYO</div>
              <p>Xavier Moncayo · MyCareerLens</p>
            </footer>
            """,
            unsafe_allow_html=True,
        )
        for column, (path, label) in zip(st.columns(4), PAGES):
            column.page_link(path, label=label)

