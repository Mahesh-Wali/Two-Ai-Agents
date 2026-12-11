# Two AI Agents

A simple Streamlit app with two separate assistants:

1. **Study Agent** – explains engineering, AIML, mathematics, and exam topics in simple English, with Kannada support when useful.
2. **Coding Mentor** – helps with C, C++, Python, Java, DSA, lab programs, and debugging.

## Run on your computer

1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Open the terminal and run:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Install packages and start:

```bash
pip install -r requirements.txt
streamlit run app.py
```

The app opens in your browser. Paste your Gemini API key in the sidebar.

## Get a Gemini API key

Create a key in [Google AI Studio](https://aistudio.google.com/app/apikey). Usage limits and availability depend on Google's current account and model policies.

## Deploy and get a public link

GitHub stores the project code. Streamlit Community Cloud hosts the running app and gives you a public URL.

1. Create a GitHub repository named `Two-AI-Agents`.
2. Upload `app.py`, `requirements.txt`, `README.md`, and `.gitignore` to the repository.
3. Open [Streamlit Community Cloud](https://share.streamlit.io/) and sign in with GitHub.
4. Choose **Create app**, select your `Two-AI-Agents` repository, branch `main`, and main file `app.py`.
5. In the app's **Settings → Secrets**, add:

```toml
GOOGLE_API_KEY = "paste-your-key-here"
```

6. Deploy. Streamlit will provide a public app URL that you can open directly and share.

> Never upload your API key to GitHub or commit `.streamlit/secrets.toml`.

## API key note

For local use, paste the key in the sidebar. For a deployed app, add it through Streamlit's Secrets settings. The app reads `GOOGLE_API_KEY` from Streamlit Secrets automatically. If it is not configured, it asks for the key in the sidebar.
