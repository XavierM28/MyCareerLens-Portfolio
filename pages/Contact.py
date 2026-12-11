"""Professional contact page with private email delivery."""

import logging
import re
import smtplib
import ssl
from email.message import EmailMessage

import streamlit as st
from streamlit.errors import StreamlitSecretNotFoundError

from hub_layout import LINKEDIN, render_footer, render_navigation

logger = logging.getLogger(__name__)


def deliver_message(config, name, reply_to, message):
    email = EmailMessage()
    email["Subject"] = "New MyCareerLens contact message"
    email["From"] = config["sender"]
    email["To"] = config["recipient"]
    email["Reply-To"] = reply_to
    email.set_content(f"Name: {name}\nEmail: {reply_to}\n\n{message}")

    context = ssl.create_default_context()
    port = int(config.get("port", 587))
    if port == 465:
        with smtplib.SMTP_SSL(config["host"], port, timeout=10, context=context) as smtp:
            smtp.login(config["username"], config["password"])
            smtp.send_message(email)
    else:
        with smtplib.SMTP(config["host"], port, timeout=10) as smtp:
            smtp.starttls(context=context)
            smtp.login(config["username"], config["password"])
            smtp.send_message(email)


st.set_page_config(page_title="Contact | Xavier Moncayo", layout="wide", initial_sidebar_state="collapsed")
render_navigation()
st.markdown(
    """
    <style>
    .stMain .stMainBlockContainer { max-width:1160px; padding-inline:clamp(1.1rem,4vw,3rem); }
    .st-key-contact_content h1 { color:#182032; font-size:clamp(2.25rem,5vw,3.8rem);
        letter-spacing:-.05em; line-height:1.05; padding-bottom:1.4rem; }
    .st-key-contact_content h2 { color:#182032; font-size:1.45rem; padding-top:0; }
    .st-key-contact_content p { color:#455166; line-height:1.55; }
    .st-key-contact_content [data-testid="stHorizontalBlock"] { gap:clamp(1rem,4vw,3rem); }
    .st-key-contact_panel { background:#f6f4fc; border:1px solid #e9e4f2;
        border-radius:16px; padding:clamp(1rem,3vw,1.8rem); }
    .st-key-contact_content :is([data-testid="stLinkButton"],[data-testid="stFormSubmitButton"])
        :is(a,button) { background:#5845ad; border-color:#5845ad; color:#fff; }
    .st-key-contact_content :is([data-testid="stLinkButton"],[data-testid="stFormSubmitButton"])
        :is(a,button) p { color:inherit; }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.container(key="contact_content"):
    st.title("Contact")
    linkedin, direct = st.columns([1, 1.35])
    with linkedin:
        st.header("Connect on LinkedIn")
        st.write("Hiring for technical program delivery or exploring an AI project? I’d be glad to connect.")
        st.link_button("Connect on LinkedIn", LINKEDIN, type="primary")
    with direct, st.container(key="contact_panel"):
        st.header("Send me a message")
        st.write("You can also reach me by email. Leave your name, email, and a short note, and I’ll get back to you.")
        with st.form("contact_message", clear_on_submit=False, border=False):
            name = st.text_input("Name", max_chars=100).strip()
            address = st.text_input("Email", placeholder="you@example.com", max_chars=254).strip()
            message = st.text_area("Message", placeholder="What would you like to talk about?", max_chars=4000).strip()
            submitted = st.form_submit_button("Send message", type="primary")

        if submitted:
            if not name or not message or not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", address):
                st.error("Please enter your name, a valid email address, and a message.")
            else:
                try:
                    config = st.secrets.get("contact_email", {})
                except (FileNotFoundError, StreamlitSecretNotFoundError):
                    config = {}
                required = ("host", "username", "password", "sender", "recipient")
                if not all(config.get(key) for key in required):
                    st.info("Email delivery is still being set up. You can reach me on LinkedIn in the meantime.")
                else:
                    try:
                        deliver_message(config, name, address, message)
                    except (OSError, smtplib.SMTPException, ValueError) as error:
                        logger.warning("Contact delivery failed (%s).", type(error).__name__)
                        st.error("Your message couldn’t be sent. Please try again or reach me on LinkedIn.")
                    else:
                        st.success("Thanks for reaching out! Your message was sent.")

render_footer()


