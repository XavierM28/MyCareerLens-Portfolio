"""Public MyCareerLens homepage. Run with Streamlit."""

from pathlib import Path

from hub_layout import render_footer, render_navigation

import streamlit as st

st.set_page_config(page_title="Xavier Moncayo | MyCareerLens", layout="wide", initial_sidebar_state="collapsed")

def render_homepage():
    st.markdown(
        """
        <style>
        .stMain { background: #fff; color: #182032; }
        .stMainBlockContainer { max-width: 1160px; padding: 3rem clamp(1.1rem, 4vw, 3rem) 4rem; }
        .stMainBlockContainer h1, .stMainBlockContainer h2, .stMainBlockContainer h3 { color: #182032; }
        .stMainBlockContainer p { color: #455166; }
        .mcl-intro, .mcl-about { display:grid; grid-template-columns:1.12fr .88fr; gap:clamp(1.5rem,5vw,4rem);
            align-items:center; padding:clamp(2rem,6vw,5rem) 0; }
        .mcl-intro h1 { font-size:clamp(2.7rem,6vw,5.1rem); line-height:.99; padding:0;
            letter-spacing:-.065em; margin:.65rem 0 1rem; }
        .mcl-nameplate { width:fit-content; max-width:100%; }
        .mcl-hero-logo { display:block; width:clamp(9rem, 21vw, 16rem); height:auto; max-width:100%; margin:0 auto 1.15rem; }
        .mcl-hello { color:#5845ad; font-size:1rem; font-weight:750; }
        .mcl-role { font-size:clamp(1.06rem,2vw,1.35rem); max-width:37rem; font-weight:650; }
        .mcl-actions { display:flex; flex-wrap:wrap; gap:.7rem; margin-top:1.5rem; }
        .mcl-actions a { display:inline-block; padding:.7rem 1.15rem; border:1px solid #5845ad;
            border-radius:8px; text-decoration:none; color:#453385; font-weight:700; }
        .mcl-actions a:first-child { background:#5845ad; color:#fff; }
        .mcl-actions a:hover { text-decoration:underline; text-underline-offset:.22em; }
        .mcl-art { display:block; width:100%; height:auto; border-radius:28px; background:#f6f2ff; }
        .mcl-about { grid-template-columns:.85fr 1.15fr; border-top:1px solid #eeeaf6; }
        .mcl-about h2, .mcl-feature h2 { padding:0; margin:0 0 .65rem; }
        .mcl-path { display:grid; gap:.75rem; margin:0; padding:1.5rem 1.75rem;
            list-style:none; background:#f5f2fc; border-radius:12px 42px 12px 12px; }
        .mcl-path li { color:#332367; font-weight:650; padding:.55rem 0; border-bottom:1px solid #dfd7f4; }
        .mcl-path li:last-child { border:0; }
        .mcl-feature { display:grid; grid-template-columns:1fr 1fr; gap:2rem;
            background:#f6f4fc; border-radius:16px; padding:clamp(1.25rem,4vw,2.8rem); margin:0 0 2rem; }
        .mcl-feature.mcl-ata { background:#edf6f4; }
        .mcl-ata .mcl-stats dt { color:#246657; }
        .mcl-stats { margin:0; }
        .mcl-stats div { display:grid; grid-template-columns:minmax(7.5rem,1fr) 2fr;
            align-items:baseline; gap:.75rem; border-bottom:1px solid #d9d2ec; padding:.7rem 0; }
        .mcl-stats div:last-child { border-bottom:0; }
        .mcl-stats dt { color:#5140a0; font-weight:750; font-size:1.45rem; }
        .mcl-stats dd { margin:0; color:#364357; }
        .stMainBlockContainer h2 { scroll-margin-top:4.5rem; }
        .mcl-projects { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:1rem; margin:0 0 2rem; }
        .mcl-projects article { padding:1.2rem; border:1px solid #e3deef; border-radius:12px; }
        .mcl-projects article h3, .mcl-career h3 { padding:0; margin:0 0 .35rem; font-size:1.12rem; }
        .mcl-projects article .mcl-result { color:#5140a0; font-weight:700; }
        .st-key-hub_tools, .st-key-hub_skills { margin-top:.8rem; }
        .mcl-skills article { background:#edf4fa; border-color:#dbe6f0; }
        .mcl-skills article p { margin:0; }
        .mcl-skills { margin-bottom:.7rem; }
        .mcl-tool-list { display:grid; grid-template-columns:repeat(2,minmax(0,1fr));
            gap:.65rem 1.75rem; margin:0; }
        .mcl-tool-list div { border-top:1px solid #e5e2ee; padding:.65rem 0; }
        .mcl-tool-list dt { font-weight:700; color:#332367; }
        .mcl-tool-list dd { margin:.2rem 0 0; color:#455166; }
        @media (max-width:600px) { .mcl-tool-list { grid-template-columns:1fr; } }
        .mcl-career article { display:grid; grid-template-columns:10rem minmax(0,1fr); gap:1rem;
            border-left:2px solid #a498d9; padding:0 0 1.2rem 1rem; }
        .mcl-career .mcl-date, .mcl-career .mcl-employer { font-weight:650; color:#455166; }
        @media (max-width:720px) {
            .mcl-intro, .mcl-about, .mcl-feature, .mcl-projects, .mcl-career article { grid-template-columns:1fr; }
            .mcl-intro { padding-top:2rem; }
            .mcl-about .mcl-path { order:1; }
            .mcl-art { max-width:24rem; margin-inline:auto; }
        }
        </style>
        <section class="mcl-intro" aria-labelledby="xavier-moncayo">
          <div>
            <div class="mcl-nameplate">
                <img class="mcl-hero-logo" width="640" height="329" src="data:image/webp;base64,__HERO_LOGO__" alt="Xavier Moncayo personal logo">
                <span class="mcl-hello">Hello, I’m</span>
                <h1 id="xavier-moncayo">Xavier Moncayo</h1>
            </div>
            <p class="mcl-role">Senior Project Manager | Client Delivery,<br>Process Improvement &amp; Technical Projects</p>
            <div class="mcl-actions">
              <a href="app/static/Xavier_Moncayo_Resume.pdf" target="_blank" rel="noopener">View r&#233;sum&#233; (PDF)</a>
              <a href="#next-step">Connect</a>
            </div>
          </div>
          <img class="mcl-art" width="780" height="780" alt="Illustration of a project manager reviewing charts at a desk" src="data:image/webp;base64,__HERO_ART__">
        </section>
        <section class="mcl-about" aria-labelledby="about">
          <ul class="mcl-path" aria-label="Professional background">
            <li>Graphic design and marketing</li>
            <li>Benefits project delivery</li>
            <li>Python and applied AI</li>
          </ul>
          <div>
            <h2 id="about">A little about me</h2>
            <p>I started in graphic design and marketing, where I learned to see things from the audience’s point of view.
            At Navia, I bring that same instinct to helping clients turn complex benefits data into statements employees can understand.
            Now I’m applying Python and AI to build and test workflows that turn raw data into useful results.</p>
          </div>
        </section>
        """.replace("__HERO_ART__", HERO_ART).replace("__HERO_LOGO__", HERO_LOGO),
        unsafe_allow_html=True,
    )



# Embedded placeholder illustration keeps the homepage update to a single file.
HERO_ART = (
    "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"
    "GHPSFPO51cYAAA=="
)

# Personal logo embedded for a one-file homepage update.
HERO_LOGO = (
    "UklGRkBNAABXRUJQVlA4IDRNAABQ/QCdASqAAkkBPjEYikOiIaESulTwIAMEsbd+F578CpLzspPJ/i+xksP2/+6fuP/ff23+YarP"
    "2D+xf3T/DflJ8fewPq/zP/Ifz//Of27/Gf9j+///////cX/G/7T++e5/9Of8P3BP4r/LP9D/aP8x/2P8X///mW/0n9y9337reov+"
    "of3D/u/6X3cP7P/mP9H7qP6l/kv9l/iv85///oA/l39p/6v50fF37B/7o+wF/Rv8p/1PZt/1X/2/y//A///0S/st/7v9R/u///9B"
    "f89/vv/n/bL///IB/xP//7AH/G///sAfv/7c/TT+sfkd4Df2b+7/st/d/+17O/ivzL9X/r/7Df23/tf6n47v7Pxjedfy//a9D/41"
    "9a/uv9m/yP+r/v37cfHn+I/Mv+9fsZ7r/Kb+5/MD4CPxL+R/3L+0/sX/hP/l/nPqs+R7ePXv9n/2P8T7BfsZ9G/xv92/cL/Efu57"
    "VP+N6OfYH/h+4F/Jf6n/qP8L+8v+R///1F/0/Bh/E/8X2Af6R/g/+h/j/yd+lT+N/4X+K/1H7Re0384/v3/J/wP+f/aH7Bf5P/Sv"
    "9H/eP8v/2v8X///+790P/Q9t37V/+L3N/12/7/5///8lIi1C2kVVngJtbSKqzwE2tpFVZ4CbW0iqs66XP45V9cWA3ADLub3pH3gI"
    "i1C2kVVngJtbSKqzv0n2pIpO3TdRG+HM1EwCESMNIbLDiWePNEohR+prkjj+ZJqkCkhyO0gi98kZFWFZyf96TPCqs8BNraRVWeAm"
    "1tIqWRDJnb2qbKHv2D6e8s6uEN5zafeyltLFA3PgyqxA6M7mMlvYkH2Pp7bkIT4KS1AqfAh3KDq6+Z0FeWz6aydQeqZkgHaDa2kV"
    "VngJtbSKqzqLrEqZjF4Im/vhXe1ep8GbN5wRB35Pu5Y8QNxIJLOmQreZbSINaQAN6KGOJ2Ig2oq2eZeEboX7xW/XxwelxmpZejIp"
    "W8cIrID/cFLTnoi1C2kVVngH5CabsGoLCO2Sete5o4hQ3VSdeKagtHng31UvzLYu51nb3Efa97rdIoYEDgENsowwb5uQ4BVWOGMQ"
    "dyCvUPlbGQokUMT/fZJURFqFtIqrOuqFUSQgjOApqUdEsYiRN+rVc/AZrzvj6NrorPNFuQcwM/zFtmdXRp2avR+nHqFCC9Q5r4n4"
    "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"
)

render_navigation()
render_homepage()

st.markdown(
    """
    <section class="mcl-feature" aria-labelledby="delivery-at-navia">
      <div>
        <h2 id="delivery-at-navia">My Role at Navia</h2>
        <p>As Senior Project Manager, I own the delivery of employee benefits statements from kickoff through mailing.
        I serve as the primary client contact and coordinate data intake, testing, approvals, and production across
        client and internal teams. I use Excel and Fringe Facts to validate compensation data and benefits calculations
        before personalized statements go to print.</p>
      </div>
      <dl class="mcl-stats" aria-label="Project delivery outcomes">
        <div><dt>45</dt><dd>Client projects managed in 2025</dd></div>
        <div><dt>50,000+</dt><dd>Statements delivered in about five weeks on one university project</dd></div>
        <div><dt>2–3 months</dt><dd>Delivery time on several projects after process changes, down from 4–5 months</dd></div>
      </dl>
    </section>
    """,
    unsafe_allow_html=True,
)

st.header("AI and Python projects")
st.markdown(
    "Through my Business AI studies, I’m building and testing Python and AI workflows to see where "
    "they improve data validation, scenario coverage, and recurring analysis."
)
st.markdown(
    """
    <div class="mcl-projects">
      <article>
        <h3>MyCareerLens</h3>
        <p class="mcl-result">261 live listings narrowed to 2 matches</p>
        <p>I built a scheduled Python workflow that collects and filters job listings, removes
        duplicates, and logs each run. A private Streamlit dashboard shows the shortlist and usage history.</p>
      </article>
      <article>
        <h3>AI-assisted benefits QA</h3>
        <p class="mcl-result">50 of 50 scenarios covered</p>
        <p>I used fictional employee data to compare targeted test-group selection with random sampling.
        The random groups averaged 34 scenarios.</p>
      </article>
      <article>
        <h3>Benford’s Law analysis</h3>
        <p class="mcl-result">Scheduled SEC filing analysis</p>
        <p>I built a Python workflow to retrieve filing data and compare leading-digit frequencies
        with Benford’s Law. I used doctests to check the calculations.</p>
      </article>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <section class="mcl-feature mcl-ata" aria-labelledby="creative-leadership-at-ata">
      <div>
        <h2 id="creative-leadership-at-ata">Creative Leadership at ATA</h2>
        <p>I designed a unified logo series for ATA’s Spring Nationals, Fall Nationals, and World Championships.
        After moving into creative management, I led a five-person team and coordinated ATA’s 50th-anniversary
        campaign across large-format signage, merchandise, print, and digital media.</p>
      </div>
      <dl class="mcl-stats" aria-label="ATA team and event scope">
        <div><dt>20,000</dt><dd>Event T-shirts sold in six days at 2019 ATA Worlds</dd></div>
        <div><dt>25,000</dt><dd>Participants at 2019 ATA Worlds</dd></div>
        <div><dt>3</dt><dd>Major events unified by one visual identity series</dd></div>
      </dl>
    </section>
    """,
    unsafe_allow_html=True,
)

st.header("Career experience")
st.markdown(
    "My work in marketing, print production, and creative leadership taught me how to take "
    "a project from a client brief to a finished product. I bring that experience to benefits delivery today."
)
st.markdown(
    """
    <div class="mcl-career">
      <article>
        <div class="mcl-date">Sep 2021–Present</div>
        <div><h3>Senior Project Manager</h3><div class="mcl-employer">Navia Benefit Solutions, Inc.</div>
        <p>Promoted from Project Manager in spring 2026. I guide clients through kickoff, intake, testing,
        approvals, production, and delivery. I use Excel and Fringe Facts to validate benefits data
        and calculations before production.</p></div>
      </article>
      <article>
        <div class="mcl-date">Sep 2015–Jan 2020</div>
        <div><h3>Creative Manager and Graphic Design Artist</h3><div class="mcl-employer">ATA International</div>
        <p>I moved from Graphic Design Artist to Creative Manager in November 2018. I led a five-person
        creative team and coordinated design and production for national and world events.</p></div>
      </article>
      <article>
        <div class="mcl-date">Apr 2014–Jun 2015</div>
        <div><h3>Production Manager</h3><div class="mcl-employer">Pinnacle Signs and Graphics</div>
        <p>I managed large-format print and signage production and prepared client proposals and installation plans.</p></div>
      </article>
      <article>
        <div class="mcl-date">Feb 2012–May 2015</div>
        <div><h3>Marketing Manager / Sales</h3><div class="mcl-employer">Kinloch Plantation Products, LLC</div>
        <p>I supported retail and wholesale sales through customer outreach, website management,
        and campaigns, and coordinated national product distribution.</p></div>
      </article>
    </div>
    """,
    unsafe_allow_html=True,
)

st.header("Education and community")
study, community = st.columns(2)
with study:
    st.subheader("Education")
    st.markdown(
        "**Wright State University**  \nBusiness Artificial Intelligence Minor, in progress\n\n"
        "**University of Louisiana Monroe**  \nBFA in Graphic Design"
    )
with community:
    st.subheader("Community and languages")
    st.markdown("**Springboro Robotics**  \nCoach since 2024\n\n**English and Spanish**  \nBilingual")

with st.container(key="hub_tools"):
    st.subheader("Tools")
    st.markdown(
        """
        <dl class="mcl-tool-list">
          <div><dt>Project and benefits delivery</dt><dd>Wrike, Microsoft Excel, Fringe Facts</dd></div>
          <div><dt>Python development and reporting</dt><dd>Python, VS Code, Jupyter Notebook, Streamlit, SQLite</dd></div>
          <div><dt>Design and media</dt><dd>Adobe Creative Cloud (Photoshop, Illustrator, InDesign, Lightroom, After Effects), Cinema 4D</dd></div>
          <div><dt>Print and signage production</dt><dd>Roland VersaWorks, Flexi Cloud</dd></div>
        </dl>
        """,
        unsafe_allow_html=True,
    )

with st.container(key="hub_skills"):
    st.subheader("Skills")
    st.markdown(
        """
        <div class="mcl-projects mcl-skills">
          <article>
            <h3>Project delivery</h3>
            <p>Complex project management, client communication, stakeholder management, and cross-functional coordination.</p>
          </article>
          <article>
            <h3>Data and quality assurance</h3>
            <p>Excel data validation, benefits calculations, scenario-based testing, and Python workflow automation.</p>
          </article>
          <article>
            <h3>Creative leadership</h3>
            <p>Graphic design, campaign production, event branding, and creative team management.</p>
          </article>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown('<div id="next-step"></div>', unsafe_allow_html=True)
with st.container(key="hub_cta"):
    st.header("Let’s talk about what you’re building")
    st.write("I’m interested in roles that bring together technical delivery, process improvement, and applied AI.")
    primary, secondary = st.columns(2)
    primary.page_link("pages/Contact.py", label="Start a conversation")
    secondary.page_link("pages/Creative_Portfolio.py", label="Explore creative work")
resume = Path(__file__).resolve().parent / "static" / "Xavier_Moncayo_Resume.pdf"
if resume.is_file():
    st.download_button("Download résumé", resume.read_bytes(), "Xavier_Moncayo_Resume.pdf", "application/pdf")
render_footer()

