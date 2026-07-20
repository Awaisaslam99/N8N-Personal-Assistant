#  N8N Personal AI Assistant

An automated personal assistant ecosystem that bridges a user-friendly frontend chat interface with powerful multi-tool automation backgrounds. The system uses **n8n** as the orchestrator to manage workflows and a custom **Streamlit** dashboard to interact with the assistant.

---

## 🚀 Key Features

*   **📅 Smart Calendar Management:** Automatically schedules, updates, and fetches calendar events.
*   **✅ Task & To-Do Lists:** Dynamically manages tasks and synchronizes checklists with Google Tasks.
*   **🔍 Real-Time Web Search:** Integrates SerpApi via Google Search tools to answer real-time questions and fetch current information.
*   **📝 Document & Note Automation:** Accesses and provisions workflows for quick document writing and structured note management inside Google Docs.
*   **📧 Email Summarization & Action:** Reads incoming messages, creates concise summaries, and coordinates automated drafts or replies.
*   **💰 Expense Tracking:** Tracks budgeting lines and inputs via unified webhook handling.

---

## 🛠️ Project Structure

```text
n8n-personal-assistant/
├── 🐍 app.py               # Streamlit Frontend Chat Interface
├── 🐍 main.py              # Application core entry point
├── 🐍 test_webhook.py     # Script to simulate workflow execution triggers
├── 📝 workflow.json        # Exported n8n production AI Agent workflow
└── ⚙️ .gitignore          # Git exclusion filters (caches, virtualenvs)
💻 Getting Started Locally
1. Clone the Repository
Bash
git clone [https://github.com/Awaisaslam99/N8N-Personal-Assistant.git](https://github.com/Awaisaslam99/N8N-Personal-Assistant.git)
cd N8N-Personal-Assistant
2. Set Up the Virtual Environment
PowerShell
# Create the environment
python -m venv .venv

# Activate the environment (Windows PowerShell)
.venv\Scripts\Activate.ps1
3. Install Required Dependencies
Ensure you have streamlit and requests installed:

Bash
pip install streamlit requests
4. Import the n8n Workflow
Open your n8n instance canvas.

Open the workflow.json file in this repository and copy its content.

Paste the JSON directly into the n8n canvas (Ctrl + V).

Update the Webhook node production/test URLs and link your respective Google OAuth credentials.

🏃‍♂️ Running the Web Application
To fire up the chat dashboard interface, run:

Bash
streamlit run app.py
The interface will automatically deploy and open in your browser at http://localhost:8501.

⚙️ Configuration & Environment Notes
Timezone Consistency: The workflow and agent prompt structures are calibrated explicitly to target Asia/Karachi (UTC+5) to eliminate conversion offsets.

AI Context Rules: The integrated system uses absolute base parameters to handle parsing operations dynamically (e.g., matching temporal phrases like "tomorrow" to the precise calendar track).


---