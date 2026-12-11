"""A gallery of Xavier's selected graphic design work."""

from pathlib import Path

import streamlit as st

from hub_layout import LINKEDIN, render_footer, render_navigation

st.set_page_config(page_title="Creative Portfolio | Xavier Moncayo", layout="wide", initial_sidebar_state="collapsed")
render_navigation()
art = Path(__file__).resolve().parents[1] / "assets" / "creative"
sections = (
    (None, (
        ("ATA event identities", "ata-event-identities.jpg",
         "Event marks for Fall Nationals, Spring Nationals, and the World Expo."),
        ("Get ATA Fit", "get-ata-fit.jpg",
         "Two campaign layouts with different treatments of the same message."),
    )),
    ("Marketing and print", (
        ("Training promotions", "training-promotions.jpg",
         "A set of promotional graphics for martial arts training and workshops."),
        ("Editorial and advertising", "editorial-advertising.jpg",
         "Print layouts that combine photography, headlines, and promotional copy."),
        ("Event and seasonal graphics", "event-seasonal-graphics.jpg",
         "A collection of illustrated event and seasonal promotions."),
        ("Merchandise and event materials", "merchandise-event-materials.jpg",
         "Design samples for apparel, print collateral, and event signage."),
    )),
    ("Social graphics and sports artwork", (
        ("Life Skills", "life-skills.jpg",
         "Social cover graphics that give each theme its own visual treatment."),
        ("Lionel Messi sports artwork", "messi-sports-artwork.jpg",
         "A sports composition built around a stadium scene and expressive typography."),
    )),
)


st.markdown(
    """
    <style>
    .stMain .stMainBlockContainer { max-width:1160px; padding-inline:clamp(1.1rem,4vw,3rem); }
    .st-key-creative_gallery h1 { color:#182032; font-size:clamp(2.25rem,5vw,3.8rem);
        letter-spacing:-.05em; line-height:1.05; padding:0 0 .45rem; text-align:center; }
    .st-key-creative_opening { margin-top:clamp(1.25rem, 3vw, 2.5rem); }
    .st-key-creative_gallery h2 { color:#182032; font-size:clamp(1.4rem,3vw,2rem);
        letter-spacing:-.035em; padding:0; }
    .st-key-creative_gallery h3 { color:#182032; font-size:1.2rem; padding:0; }
    .st-key-creative_gallery p { color:#455166; font-size:1rem; line-height:1.55; }
    .st-key-creative_gallery [class*="st-key-creative_piece_"] { margin-bottom:1.45rem; }
    .st-key-creative_gallery [data-testid="stImage"] img { border-radius:10px; }
    .st-key-creative_gallery [class*="st-key-creative_section_"] {
        padding-top:1.45rem; margin-top:1rem; border-top:1px solid #e5e2ee;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.container(key="creative_gallery"):
    st.title("Creative Portfolio")
    for section_index, (section, projects) in enumerate(sections):
        key = f"creative_section_{section_index}" if section else "creative_opening"
        with st.container(key=key):
            if section:
                st.header(section)
            for title, filename, description in projects:
                with st.container(key=f"creative_piece_{Path(filename).stem}"):
                    st.image(str(art / filename), width="stretch")
                    if section:
                        st.subheader(title)
                    else:
                        st.header(title)
                    st.write(description)

    st.link_button("Connect on LinkedIn", LINKEDIN)

render_footer()

