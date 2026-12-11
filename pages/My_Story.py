"""A first-person introduction to Xavier's professional background."""

from base64 import b64encode
from pathlib import Path

import streamlit as st

from hub_layout import render_footer, render_navigation

st.set_page_config(page_title="My Story | Xavier Moncayo", layout="wide", initial_sidebar_state="collapsed")
render_navigation()

st.markdown(
    """
    <style>
    .stMain .stMainBlockContainer { max-width:1320px; padding-inline:clamp(1.1rem,4vw,3rem); }
    .st-key-about_story h1 { color:#182032; font-size:clamp(2.25rem,5vw,3.8rem);
        letter-spacing:-.05em; line-height:1.05; padding:0 0 clamp(1rem,3vw,2rem); }
    .st-key-about_story [data-testid="stHorizontalBlock"]:has(.st-key-about_photos) {
        display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1.2fr);
        align-items:start; gap:clamp(2.25rem,5.5vw,4.75rem);
    }
    .st-key-about_story [data-testid="stHorizontalBlock"]:has(.st-key-about_photos) > [data-testid="stColumn"] {
        width:100%; min-width:0;
    }
    @media (max-width:820px) {
        .st-key-about_story [data-testid="stHorizontalBlock"]:has(.st-key-about_photos) {
            grid-template-columns:1fr;
        }
    }
    .st-key-about_story h2 { color:#182032; font-size:1.25rem; padding:0 0 .25rem; }
    .st-key-about_story p { color:#455166; font-size:1rem; line-height:1.6; }
    .st-key-about_story [class*="st-key-story_block_"] { margin-bottom:.5rem; }
    .about-photo-grid { display:grid; grid-template-columns:1.14fr 1fr;
        gap:clamp(.65rem,1.5vw,1rem); align-items:start; }
    .about-photo-stack { display:grid; gap:1.15rem; }
    .about-photo-grid figure { margin:0; }
    .about-photo-grid > figure:last-child { grid-column:1 / -1; width:min(100%,29rem); margin:.85rem auto 0; }
    .about-photo-grid img { display:block; width:100%; height:auto; border-radius:10px; }
    .about-photo-grid figcaption { color:#455166; font-size:.86rem; line-height:1.4; margin-top:.4rem; }
    </style>
    """,
    unsafe_allow_html=True,
)

photos = Path(__file__).resolve().parents[1] / "assets" / "about"

def photo(filename, alt, caption):
    image = b64encode((photos / filename).read_bytes()).decode("ascii")
    return (
        f'<figure><img src="data:image/jpeg;base64,{image}" alt="{alt}">'
        f'<figcaption>{caption}</figcaption></figure>'
    )


with st.container(key="about_story"):
    st.title("My story")
    narrative, gallery = st.columns([1.75, 1])
    with narrative:
        with st.container(key="story_block_0"):
            st.header("From design to creative leadership")
            st.markdown(
                """
                Hi, I’m Xavier. I studied graphic design at the University of Louisiana Monroe and spent four
                years working at the university’s Computer Center, learning about software and hardware along the
                way. I liked figuring out what would connect with an audience and then working out how to make it real.

                Early in my career, I helped build a marketing department at Kinloch, worked hands-on in sign
                production at Pinnacle, and later led a five-person creative team at ATA International. I also
                worked with the author of the children’s book *Busker the Tusker*
                on its page layouts and design.
                """
            )
        with st.container(key="story_block_1"):
            st.header("What I do at Navia")
            st.markdown(
                """
                These days, I’m a Senior Project Manager at Navia. I’m the person clients work with from the first
                call until their employee benefits statements are mailed. Some days I’m talking with a client about
                what they want employees to understand. Other days I’m in Excel or Fringe Facts, tracing a
                calculation to understand why a number in a statement looks off. I enjoy both sides of that work.
                """
            )
        with st.container(key="story_block_2"):
            st.header("Where I’m headed with AI")
            st.markdown(
                """
                That curiosity is what brought me to Business AI at Wright State University. I wanted to understand
                how to build tools that solve problems I recognize from work and everyday life. With MyCareerLens,
                I used Python to turn a recurring job search into a workflow that gathers listings, filters them,
                and gives me a shortlist I can review. I’ve also explored how AI can help with quality assurance
                using fictional employee data.

                I’d like to bring that mix of creativity, client experience, and technical work to AI implementation.
                I'm especially interested in what happens after a tool is built. How do people learn to use it?
                How do they know it works? And does it make their day a little easier?

                Thanks for taking the time to get to know me! If you're working on an idea or you're curious
                about anything you saw here, send me a note. I'd love to hear what you're working on.
                """
            )

        st.page_link("pages/Contact.py", label="Let’s get in touch…")

    with gallery:
        with st.container(key="about_photos"):
            banner = photo("ata-worlds.jpeg", "Xavier next to the ATA Worlds anniversary banner",
                           "ATA’s 50th-anniversary display, 2019 World Expo.")
            shirt = photo("ata-shirt.jpeg", "Xavier showing the ATA Worlds anniversary T-shirt",
                          "The 2019 ATA Worlds event T-shirt.")
            jet = photo("blue-angels.jpeg", "Xavier standing beside a Blue Angels jet",
                        "Next to a U.S. Navy Blue Angels jet.")
            navia = photo("navia-team.jpeg", "Xavier with colleagues at Navia Benefit Solutions",
                          "With colleagues at Navia Benefit Solutions.")
            st.markdown(
                f'<div class="about-photo-grid">{banner}'
                f'<div class="about-photo-stack">{shirt}{jet}</div>{navia}</div>',
                unsafe_allow_html=True,
            )

render_footer()

