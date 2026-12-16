🛡️ AI-Powered Personal Scam Advisor

An Intelligent Multi-Agent Cybersecurity Assistant

📌 About the Project

AI-Powered Personal Scam Advisor is a cybersecurity application developed using Generative AI and Agentic AI to help users identify potential online scams, phishing messages, and suspicious URLs.

The application analyzes user-submitted messages, investigates suspicious links, assesses potential risks, and provides personalized safety recommendations.

It uses a multi-agent architecture where each AI agent performs a specific task in the scam detection process.

🎯 Project Objectives

- Identify potential online scams and phishing messages.
- Analyze suspicious URLs and their characteristics.
- Assess potential security risks.
- Provide personalized safety recommendations.
- Help users make safer decisions while using digital platforms.

✨ Key Features

- AI-Based Message Analysis: Analyzes messages to identify suspicious language and possible scam patterns.
- URL Investigation: Extracts URLs and checks suspicious URL characteristics.
- Risk Assessment: Generates risk levels such as Low, Medium, High, and Critical.
- Safety Recommendations: Provides practical advice to help users stay safe.
- Multi-Agent Workflow: Uses multiple specialized agents coordinated through LangGraph.
- Interactive Interface: Provides a simple interface using Streamlit.

🤖 Multi-Agent Architecture

The project consists of four specialized agents:

1. Message Analyzer Agent

Analyzes the user's message and identifies suspicious words, urgency, financial requests, and requests for sensitive information.

2. URL Investigator Agent

Extracts URLs using Regular Expressions (Regex) and examines suspicious URL patterns using Python logic.

3. Risk Assessor Agent

Combines the findings from the previous agents and generates a risk level, estimated risk score, and explanation.

4. Safety Advisor Agent

Provides safety recommendations and suggests precautions to avoid potential online scams.

🔄 Project Workflow

1. User enters a suspicious message.
2. Message Analyzer examines the message.
3. URL Investigator extracts and checks available links.
4. Risk Assessor evaluates the findings.
5. Safety Advisor generates recommendations.
6. Results are displayed through the Streamlit interface.

🛠️ Technologies Used

Technology| Purpose
Python| Main programming language
Streamlit| Web application interface
Groq API| Access to the Generative AI model
LangGraph| Multi-agent workflow management
Regular Expressions| URL extraction
python-dotenv| Secure API key management

📂 Project Structure

AI-PERSONAL-SCAM-ADVISOR/
│
├── app.py
├── agents.py
├── requirements.txt
├── README.md
└── .env  (not uploaded)

⚙️ Installation and Setup

Step 1: Clone the repository

git clone https://github.com/ADIBA-EQBAL/AI-PERSONAL-SCAM-ADVISOR.git

Step 2: Navigate to the project folder

cd AI-PERSONAL-SCAM-ADVISOR

Step 3: Create a virtual environment

python -m venv venv

Step 4: Activate the virtual environment

For Windows:

.\venv\Scripts\activate

Step 5: Install dependencies

pip install -r requirements.txt

Step 6: Configure the Groq API key

Create a ".env" file in the project directory and add:

GROQ_API_KEY=your_groq_api_key

Replace the placeholder with your actual API key.

Note: Never upload your ".env" file or expose your API key on GitHub.

Step 7: Run the application

streamlit run app.py

Open the local URL displayed in the terminal, usually:

http://localhost:8501

💻 How to Use

1. Open the application in your browser.
2. Paste a suspicious SMS, email, WhatsApp message, or other text.
3. Click the Analyze button.
4. View the message analysis and URL investigation results.
5. Check the risk level and estimated risk score.
6. Follow the safety recommendations provided by the application.

🔮 Future Enhancements

- Integration with live URL threat intelligence services.
- Permanent analysis history using SQLite or MySQL.
- Multilingual scam detection.
- Enhanced risk assessment and threat classification.
- Improved user dashboard and reporting features.

⚠️ Disclaimer

This application helps identify potential scams using AI-based message analysis and URL pattern checks. It does not guarantee detection of every scam and does not currently provide live verification of website safety.

Users should always verify suspicious messages through official sources.

👩‍💻 Project Information

Project Name: AI-Powered Personal Scam Advisor

Domain: Artificial Intelligence and Cybersecurity

Core Concepts: Generative AI, Agentic AI, Multi-Agent Systems

Developed Using: Python, Streamlit, Groq API, and LangGraph

---

Building a safer digital experience through Artificial Intelligence. 🛡️
