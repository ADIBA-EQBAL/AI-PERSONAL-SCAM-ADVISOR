import streamlit as st
import os

from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

from agents import set_groq_client, analyze_scam



st.set_page_config(
    page_title="AI Personal Scam Advisor",
    page_icon="🛡️",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent

ENV_PATH = BASE_DIR / ".env"

load_dotenv(
    dotenv_path=ENV_PATH,
    override=True
)

api_key = os.getenv("GROQ_API_KEY")

if not api_key or not api_key.strip():

    st.error("Groq API key not found.")

    st.write("Expected .env file location:")

    st.code(str(ENV_PATH))

    st.write(
        "Make sure your .env file contains "
        "GROQ_API_KEY=your_actual_key"
    )

    st.stop()




try:

    client = Groq(
        api_key=api_key.strip()
    )

    set_groq_client(client)

except Exception as e:

    st.error(f"Groq initialization failed: {e}")

    st.stop()



if "history" not in st.session_state:

    st.session_state.history = []




with st.sidebar:

    st.title("🛡️ Scam Advisor")

    st.write(
        "Your personal online safety assistant."
    )

    st.divider()

    st.subheader("AI Agents")

    st.write("🤖 Message Analysis Agent")

    st.write("🔗 URL Investigation Agent")

    st.write("📊 Risk Assessment Agent")

    st.write("💡 Personal Safety Advisor")

    st.divider()

    st.subheader("Analysis History")

    if st.session_state.history:

        for i, item in enumerate(
            reversed(st.session_state.history)
        ):

            st.write(
                f"{i + 1}. {item['message'][:35]}..."
            )

    else:

        st.caption("No previous analyses.")



st.title(
    "🛡️ AI-Powered Personal Scam Advisor"
)

st.markdown(
    "### Your intelligent assistant for detecting online scams"
)

st.write(
    "Analyze suspicious SMS messages, emails, "
    "WhatsApp messages and website links."
)

st.divider()

st.subheader("Analyze a Suspicious Message")

message = st.text_area(
    "Paste your message here",

    placeholder=(
        "Example: Your bank account will be blocked. "
        "Click this link to verify your KYC..."
    ),

    height=160
)


analyze_button = st.button(
    "🔍 Analyze Message",
    type="primary",
    use_container_width=True
)



if analyze_button:

    if not message.strip():

        st.warning(
            "Please enter a message first."
        )

    else:

        try:

            with st.spinner(
                "AI agents are investigating your message..."
            ):

                result = analyze_scam(message)


            

            st.session_state.history.append({

                "message": message,

                "result": result

            })



            st.divider()

            st.subheader(
                "📊 Scam Analysis Report"
            )


            

            with st.expander(
                "🤖 Agent 1: Message Analysis",
                expanded=True
            ):

                st.markdown(
                    result["message_analysis"]
                )


            

            with st.expander(
                "🔗 Agent 2: URL Investigation",
                expanded=True
            ):

                url_report = result["url_report"]

                if url_report:

                    for url, warnings in url_report.items():

                        st.write(f"**URL:** {url}")

                        if warnings:

                            for warning in warnings:

                                st.warning(warning)

                        else:

                            st.info(
                                "No basic URL pattern warnings detected. "
                                "This does not establish that the URL is safe."
                            )

                else:

                    st.info(
                        "No URLs were found in the message."
                    )


            # AGENT 3

            with st.expander(
                "📊 Agent 3: Risk Assessment",
                expanded=True
            ):

                st.markdown(
                    result["risk_assessment"]
                )


            # AGENT 4

            with st.expander(
                "💡 Agent 4: Personal Safety Advisor",
                expanded=True
            ):

                st.markdown(
                    result["safety_advice"]
                )



            st.divider()

            st.caption(
                "Disclaimer: This AI assessment is informational "
                "and may contain errors. URL pattern checks are "
                "not live reputation checks. Independently verify "
                "suspicious messages and links."
            )


        except Exception as e:

            st.error(
                f"Analysis failed: {str(e)}"
            )




st.divider()

st.markdown(
    "<center>Built with Python, Streamlit, "
    "Groq and LangGraph 🛡️</center>",
    unsafe_allow_html=True
)
