# Citizen AI Assistant

A Streamlit frontend with a teal-and-navy welcome banner, two-column workspace,
service examples, streaming responses, session history, and text downloads.

## Files

- `app.py`: the redesigned frontend.
- `ollama_service.py`: an optional, working Ollama backend.
- `requirements.txt`: Python dependencies.
- `.streamlit/config.toml`: theme and localhost-only server configuration.

Already have an `ollama_service.py`? Keep it and replace only the frontend and
theme files. The frontend uses your original two function names and seven
positional arguments. `generate_stream` must yield strings, and
`generate_response` must return a string. Keep any dependencies your original
backend requires. The model configuration below applies to the included backend.

## Run on Windows

1. Install Python 3.11 or newer from https://www.python.org/downloads/.
   Enable “Add Python to PATH” during installation.
2. Install Ollama from https://ollama.com/download and open it.
3. Extract the ZIP. Open PowerShell in the extracted `citizen_ai` directory
   containing `app.py`.
4. Create the environment and install packages. These commands avoid the
   PowerShell script-activation policy entirely:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
ollama pull gemma4:e2b
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open http://localhost:8501 if your browser does not open automatically.
Keep the terminal and Ollama running. Press Ctrl+C in the Streamlit terminal to stop.

If Ollama is not running, start `ollama serve` in a separate terminal and leave
it open. Do not start a second server if Ollama is already running.

## Run on macOS or Linux

Install Python 3.11+ and Ollama, extract the archive, then open a terminal in
the `citizen_ai` folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
ollama pull gemma4:e2b
python -m streamlit run app.py
```

Open the Ollama app on macOS, or run `ollama serve` in another terminal on Linux
before pulling the model if the server is not already running.

## Model and hardware

The included backend defaults to `gemma4:e2b`, a local model. The current Ollama
quickstart describes an approximately 7.2 GB download and recommends 8 GB
available VRAM (or unified memory on a Mac). CPU/system RAM execution may be
slower. Larger context settings need more memory.

To use another installed model, run `ollama list`, copy its exact model tag,
and set the environment variable in the same terminal before launching Streamlit:

```powershell
# Windows PowerShell — replace the example value with your installed model tag
$env:OLLAMA_MODEL = "gemma4:e2b"
.\.venv\Scripts\python.exe -m streamlit run app.py
```

```bash
# macOS/Linux
export OLLAMA_MODEL="gemma4:e2b"
python -m streamlit run app.py
```

The backend defaults to `http://localhost:11434`. `OLLAMA_HOST` can override it.
Local inference stays on your machine only when using a local model and local
Ollama server. A remote host or cloud model changes where requests are processed.
Restart Streamlit after changing environment variables.

## Use the interface

Choose one of the six services, enter your request (or select “Try an example”),
and click “Generate my answer”. Adjust streaming and model settings in the sidebar.
The latest answer remains visible when you change settings. Use the history tab
to read earlier requests, download all answers, or clear the history.

History is temporary, per browser session, and may reset on refresh or restart.
It is not a multi-turn chat memory: each model request uses only the current
category and question. Download answers you want to keep.

## Troubleshooting

| Symptom | What to do |
| --- | --- |
| `ollama` command not found | Finish installing Ollama, then reopen your terminal. |
| Connection refused | Open Ollama or run `ollama serve` in a separate terminal. |
| Model not found | Run `ollama list`; pull the configured tag or set `OLLAMA_MODEL` to one that is installed. |
| Import error | Install dependencies with the same virtual-environment Python used to launch Streamlit. |
| Slow or empty response | Allow time for initial model loading. Try a smaller model/context or increase maximum output tokens. |
| Port 8501 in use | Add `--server.port 8502` to the Streamlit launch command. |

The CSS targets a few Streamlit widget attributes for appearance. Future
Streamlit changes may require small CSS updates. Package ranges allow updates;
freeze your environment with `python -m pip freeze > requirements-lock.txt` for
repeatable deployments after verifying your installation.

## Documentation

- Streamlit running guide: https://docs.streamlit.io/develop/concepts/architecture/run-your-app
- Streamlit theming: https://docs.streamlit.io/develop/concepts/configuration/theming
- Ollama local setup and model requirements: https://docs.ollama.com/quickstart
- Ollama Python client: https://github.com/ollama/ollama-python
