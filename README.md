<div align="center">
 
# ✦ Citizen AI: Everyday Help
 
### A private AI assistant that runs on your own computer. Write complaints and applications, understand electricity and water bills, learn banking terms and plan your day. No cloud AI, no API key.
 
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-FF4B4B?logo=streamlit&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-000000)
![Gemma](https://img.shields.io/badge/Model-Gemma%204-4285F4?logo=google&logoColor=white)
![Privacy](https://img.shields.io/badge/AI-100%25%20Local-2E8B57)
 
</div>
 
---
 
## 📑 Table of Contents
 
- [✨ Features](#-features)
- [🧭 How It Works](#-how-it-works)
- [🧰 Tech Stack](#-tech-stack)
- [📂 Project Structure](#-project-structure)
- [🛎️ The Six Services](#️-the-six-services)
- [🎛️ Model Settings Explained](#️-model-settings-explained)
- [🚀 Getting Started (Step by Step)](#-getting-started-step-by-step)
- [💬 Tips for Better Answers](#-tips-for-better-answers)
- [⚙️ Configuration](#️-configuration)
- [🧯 Troubleshooting](#-troubleshooting)
- [🔒 Privacy and Responsible Use](#-privacy-and-responsible-use)
- [📌 Known Limitations](#-known-limitations)
- [🗺️ Ideas for Improvement](#️-ideas-for-improvement)
- [📄 License](#-license)
 
---
 
## ✨ Features
 
| | Feature | Description |
|---|---|---|
| 🛎️ | **Six everyday services** | Complaint writing, electricity bills, water bills, formal applications, banking terms and daily-life help. |
| 💡 | **Try an example** | One click fills in a sample request for the chosen service. |
| ⚡ | **Live streaming** | Watch the answer appear word by word, or switch to a single complete answer. |
| 🎛️ | **Model controls** | Change creativity, answer length and context size from the sidebar. |
| 🗂️ | **Conversation history** | Review earlier answers during your session. |
| ⬇️ | **Downloads** | Save the latest answer, or the whole history, as a text file. |
| 🔒 | **Runs locally** | Your questions are answered by Ollama on your own computer. |
| 🛡️ | **Safe by design** | The assistant gives drafts with placeholders and never claims to file complaints or applications. |
| 🚨 | **Helpful errors** | If Ollama isn't running, the app shows exactly which commands to try. |
 
---
 
## 🧭 How It Works
 
```mermaid
flowchart LR
    U["👤 You<br/>choose a service + describe the problem"] --> A["🖥️ app.py<br/>Streamlit interface"]
    A --> S["ollama_service.py<br/>builds the request"]
    S --> O["🦙 Ollama<br/>on your computer"]
    O --> M["🧠 Gemma 4 model"]
    M --> O
    O --> S
    S -->|"streamed or complete text"| A
    A --> U
```
 
1. You pick a **service**, write your situation (or click **Try an example**) and press **Generate my answer**.
2. `ollama_service.py` combines a **system prompt** (the assistant's rules), the service name and your request, plus your chosen settings.
3. The request goes to **Ollama on your own computer**, which runs the model.
4. The answer appears in the app, and is saved to this session's history.
 
> 💡 **Each request is independent.** Earlier answers are not sent back to the model, so the assistant doesn't remember previous questions. Include all the details you need in every request.
 
---
 
## 🧰 Tech Stack
 
| Tool | Used for |
|---|---|
| **Python** | Application logic |
| **Streamlit** | Web interface, streaming output and downloads |
| **Ollama** + **Gemma 4** | Running the language model locally |
| **ollama** (Python package) | Talking to the Ollama server |
 
---
 
## 📂 Project Structure
 
```text
citizen-ai-everyday-assistant/
├── app.py                # 🖥️ Streamlit interface and styling
├── ollama_service.py     # 🦙 System prompt and calls to Ollama
├── requirements.txt      # 📋 Dependencies
├── .gitignore            # 🚫 Keeps private files out of GitHub
├── LICENSE               # 📄 MIT License
└── README.md
```
 
> 📝 If your Streamlit file is called `app_e932c5.py` or similar, rename it to `app.py` to match the run command below. `ollama_service.py` must keep its name because `app.py` imports it.
 
---
 
## 🛎️ The Six Services
 
| | Service | What it's for | Example request (built in) |
|---|---|---|---|
| ✍️ | **Complaint Writing** | Turn a concern into a clear, respectful complaint. | *Write a complaint to the municipality about irregular garbage collection in my area.* |
| ⚡ | **Electricity Bill Explanation** | Understand charges, usage and what to check. | *My usage increased from 180 to 320 units. Explain possible reasons.* |
| 💧 | **Water Bill Explanation** | Make sense of water charges and meter readings. | *My water bill is much higher than last month. How do I check for leaks?* |
| 📄 | **Formal Application Writing** | Create a well-structured application. | *Write an application to my college principal requesting three days of leave.* |
| 🏦 | **Banking Terminology** | Simple explanations of banking terms. | *Explain a savings account, fixed deposit and recurring deposit.* |
| 🌿 | **Daily Life Assistance** | Practical help for everyday questions. | *Create a realistic weekly study schedule.* |
 
### The rules the assistant follows
 
- Be friendly and write clearly, **in the language you use**.
- Use helpful headings and short paragraphs.
- For letters, give an **editable draft with placeholders** for missing details.
- For bills, explain the numbers **you provide** and never invent charges or tariffs.
- Ask for missing information when needed.
- **Never claim to file** an application or complaint for you.
 
---
 
## 🎛️ Model Settings Explained
 
Open **Model settings** in the sidebar to change how the model answers.
 
| Setting | Range (default) | What it does |
|---|---|---|
| **Temperature** | 0.0 – 2.0 (**1.0**) | Lower gives more focused, predictable answers. Higher gives more varied wording. |
| **Top P** | 0.1 – 1.0 (**0.95**) | Limits word choices to the most likely group. Lower is more conservative. |
| **Top K** | 1 – 100 (**64**) | Limits each choice to the K most likely words. |
| **Maximum output tokens** | 50 – 2000 (**500**) | The maximum answer length. Raise it for long letters. |
| **Context window** | 2048 / **4096** / 8192 / 16384 | How much text the model can consider at once. Larger windows use more memory. |
| **Stream responses** | on / off (**on**) | Show the answer as it is written, or only when it's finished. |
 
> 💡 For **bills and banking terms**, try a lower temperature (around 0.3 to 0.5). For **letters**, keep a higher maximum output length so they aren't cut off.
 
---
 
## 🚀 Getting Started (Step by Step)
 
### ✅ Prerequisites
 
- **Python 3.10 or newer**
- **pip**
- **Ollama**, a recent version, from [ollama.com/download](https://ollama.com/download). The default model needs an up-to-date Ollama, so update it if you installed it a while ago.
- Enough free memory for the model. The default `gemma4:e2b` is one of the smaller Gemma 4 sizes, so it suits most laptops. Larger sizes need much more memory.
 
---
 
### Step 1 · Get the project
 
```bash
git clone <your-repository-url>
cd citizen-ai-everyday-assistant
```
 
Or download the ZIP and extract it.
 
---
 
### Step 2 · Create a virtual environment
 
**Windows (PowerShell)**
 
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```
 
**macOS / Linux**
 
```bash
python3 -m venv .venv
source .venv/bin/activate
```
 
✅ You should see `(.venv)` at the start of your prompt.
 
---
 
### Step 3 · Install dependencies
 
Create a file named `requirements.txt` with these lines:
 
```text
streamlit>=1.45,<2
ollama>=0.4,<1
```
 
Then install:
 
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```
 
---
 
### Step 4 · Download the AI model 🦙
 
Make sure Ollama is installed and running, then pull the default model:
 
```bash
ollama pull gemma4:e2b
```
 
Check that it's available:
 
```bash
ollama list
```
 
---
 
### Step 5 · Launch the app 🚀
 
```bash
streamlit run app.py
```
 
Open the URL Streamlit prints (usually **http://localhost:8501**).
 
> If `streamlit` isn't found, use `python -m streamlit run app.py`.
 
---
 
### Step 6 · Use it 🎉
 
1. In **Your assistant**, choose a service.
2. Click **Try an example**, or describe your own situation.
3. Click **Generate my answer →**.
4. Read the answer on the right, and download it with **↓ Download answer**.
5. Open **Conversation history** to review earlier answers, download them all, or clear them.
 
> ⏳ The **first answer can be slow** because Ollama has to load the model into memory. Later answers are faster.
 
---
 
## 💬 Tips for Better Answers
 
- 🎯 **Be specific.** Say who you're writing to, the tone you want and what happened.
- 🔢 **Give real numbers for bills.** For example, "usage went from 180 to 320 units and the bill rose from ₹900 to ₹1,700". The assistant explains only what you supply.
- 🧩 **Use placeholders for personal details.** Write "[Name]" and "[Address]" in your request, then fill them in the draft yourself.
- 🌐 **Write in your own language.** The assistant is told to reply in the language you use.
- 📏 **Raise the output limit for long documents.** If an answer stops mid-sentence, increase **Maximum output tokens**.
- 🔁 **Repeat the details in follow-ups.** The model doesn't remember earlier questions.
- ✅ **Check the result.** Verify names, dates, rates and facts before sending any letter.
 
---
 
## ⚙️ Configuration
 
Two optional environment variables change where the app finds the model.
 
| Variable | Default | Meaning |
|---|---|---|
| `OLLAMA_MODEL` | `gemma4:e2b` | The model used for answers. |
| `OLLAMA_HOST` | `http://localhost:11434` | Where Ollama is running. |
 
**Use a different model (Windows PowerShell):**
 
```powershell
ollama pull <model-name>
$env:OLLAMA_MODEL = "<model-name>"
streamlit run app.py
```
 
**macOS / Linux:**
 
```bash
ollama pull <model-name>
export OLLAMA_MODEL="<model-name>"
streamlit run app.py
```
 
Other things you can edit:
 
| What to change | Where |
|---|---|
| **The assistant's personality and rules** | The system message in `ollama_service.py` |
| **The services and example requests** | The `SERVICES` dictionary at the top of `app.py` |
| **Colours and fonts** | The `<style>` block in `app.py` |
| **Request timeout** | `timeout=300.0` in `ollama_service.py` |
 
---
 
## 🧯 Troubleshooting
 
| Problem | Fix |
|---|---|
| "The response could not be completed. Check that Ollama is running..." | Start Ollama (open the Ollama app, or run `ollama serve`), then try again. Open **Troubleshooting details** in the app for the exact error. |
| Error mentioning a model not found | Run `ollama pull gemma4:e2b` (or your chosen model), and confirm it appears in `ollama list`. |
| Model fails to load or reports an unsupported model | Update Ollama to the latest version and pull the model again. |
| Very slow first answer | The model is loading into memory. Wait, then try again. A smaller model also helps. |
| Out of memory, or the computer freezes | Use a smaller model, lower the **Context window**, or close other heavy programs. |
| "The service returned no text. Try increasing the output token limit." | Raise **Maximum output tokens** in Model settings. |
| Answers stop mid-sentence | Increase **Maximum output tokens**. |
| Answers are too random | Lower **Temperature** or **Top P**. |
| `ModuleNotFoundError: No module named 'ollama'` | Activate your virtual environment and run `pip install -r requirements.txt`. |
| `ModuleNotFoundError: No module named 'ollama_service'` | The service file isn't named exactly `ollama_service.py`, or isn't next to `app.py`. |
| Ollama is on another computer | Set `OLLAMA_HOST` to its address, for example `http://192.168.1.10:11434`. |
| History disappeared | History lasts only for the browser session. Download anything you want to keep. |
| Warnings about `use_container_width` | Newer Streamlit versions are replacing it. It's only a warning. |
| `streamlit` not recognised | Use `python -m streamlit run app.py`. |
 
---
 
## 🔒 Privacy and Responsible Use
 
- 🏠 **Everything runs on your computer.** Your requests go to Ollama locally, so no cloud AI service sees them.
- 🙈 **Use placeholders anyway.** Avoid typing account numbers, passwords, ID numbers or other sensitive details. The app itself suggests using placeholders for personal information.
- ⚖️ **This is not professional advice.** The assistant isn't a lawyer, accountant, bank or government office. Treat bill explanations, banking explanations and complaint drafts as starting points.
- 🧾 **It doesn't know your local rates.** It can't look up your electricity or water tariffs. It only reasons about the numbers you give it.
- 📤 **It never sends anything.** It doesn't file complaints or applications. You must send them yourself.
- 🤖 **AI makes mistakes.** Always check names, dates, amounts and facts before using any answer.
 
---
 
## 📌 Known Limitations
 
- 🧠 **No conversation memory.** Each request is sent on its own, so follow-up questions like "make it shorter" won't work unless you repeat the context.
- 💾 **History isn't saved.** It lives in your browser session and disappears on refresh.
- 📏 **Short default answers.** The default limit of 500 tokens can cut off long letters.
- 🐢 **Speed depends on your computer.** Small local models on a laptop CPU can be slow.
- 🔎 **No live data.** The model can't check real bills, tariffs, laws or office addresses.
- 🌍 **Language quality varies.** Answers in some languages may be weaker than in English.
- 🎲 **The default temperature is 1.0.** That's creative but can vary between runs, so lower it for factual tasks.
- 🎓 This is a learning project, not a professional or legal tool.
 
---
 
## 🗺️ Ideas for Improvement
 
- [ ] Add chat memory so the assistant can handle follow-up requests
- [ ] Let users pick the model from the sidebar
- [ ] Add more services (RTI applications, job application letters, rent agreements)
- [ ] Download letters as a Word or PDF file
- [ ] Add a language selector (for example English, Hindi and Bengali)
- [ ] Let users upload a photo or PDF of a bill and extract the numbers
- [ ] Save history to a local file or SQLite
- [ ] Add a "make it shorter / more formal" button on each answer
- [ ] Add automated tests for the request-building code
 
---
 
## 📄 License
 
This project is licensed under the [MIT License](LICENSE).
 
---
 
<div align="center">
 
**Built for learning 🎓 · Made with Python, Streamlit & Ollama 🦙 · A little clarity for everyday life ✦**
 
⭐ If this project helped you, consider giving it a star!
 
</div>
 
