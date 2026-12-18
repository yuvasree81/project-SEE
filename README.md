# Project SEE — Drishti AI

**See the World Through Sound.**

Project SEE is an indoor-first assistive technology prototype. It is intended
to supplement, not replace, a white cane, guide dog, orientation-and-mobility
skills, accessible signals, or human assistance.

## Current stage

The prototype provides a Flask-served, accessible dashboard, browser-local
camera preview, still-image questions answered by a local vision-language
model, English/Telugu/Hindi interface and AI answers, browser speech, and
language-selected Tesseract OCR. It does **not** provide validated object
detection, obstacle detection, or navigation. Do not rely on it while moving.

The dashboard uses a sidebar for Dashboard, Vision, Voice output, History,
Settings, and safety information. Service cards reflect live backend checks;
they do not show sample detection counts. “Voice output” refers to browser
text-to-speech. Optional voice commands are push-to-talk and require explicit
microphone consent; the app never keeps the microphone open.

The local vision-language model can describe clearly visible objects and their
approximate positions within a captured image. This is image-grounded
identification, not a validated object detector: it does not produce reliable
bounding boxes, calibrated confidence scores, distance estimates, or obstacle
warnings.

The live camera stream stays in the browser. A still image is sent to the local
Flask app only after the user captures it, submits a question or OCR request,
and checks the consent box. Image questions go to local Ollama; the dedicated
OCR action goes to local Tesseract. Images and current conversation context
stay in page memory. Follow-up context is limited to the current page and the
last four question/answer exchanges; a new capture clears the conversation.
The configured Ollama address must resolve only to this device; remote model
hosts are rejected.

AI answers are generated from the image in English and translated locally by
the configured Ollama model into the selected interface and speech languages.
If either translation fails, the request reports an error instead of silently
substituting English. Preferences are saved in this device's local SQLite
database. Images are never stored. Text read by Tesseract is returned verbatim in its recognized language, not
translated, to avoid changing signs or labels. Its speech uses the selected
OCR language voice when available.

Safety notices, consent text, service-failure warnings, and movement limitations
intentionally remain in English until human-reviewed translations are
available. Machine-translated AI descriptions may be inaccurate and must not be
used as safety instructions.
Browser speech uses installed system voices. If the selected language has no
voice, the browser reports this and falls back to an English or system voice.
The selected voice and speech rate are applied to spoken responses.

## User settings and personalization

Open <http://127.0.0.1:5000/settings> or choose **Open all personalized
settings** from the dashboard. Preferences are stored in `drishti.db` in the project root (override its path
with `PROJECT_SEE_DATABASE`). On first startup, existing preferences and saved
text history from `instance/project_see.sqlite3` are copied into the SQLAlchemy
database, preserving the previous privacy settings and user data. The old
database is retained as a migration backup; Clear History and Delete Saved Data
also remove its stored history (and Delete Saved Data resets its settings).
The settings page lets you choose interface, speech, and OCR languages; select
an installed browser voice; set speech rate; and control automatic speech,
text size, contrast, and spoken confirmations. A missing voice falls back to
the system/English voice when available.

The optional **Local profile** field stores only a username/display name in the
`Users` table; it is not an account or login. Future saved analysis records are
associated with that profile. Saving a blank name removes the active profile
without deleting its existing history.

The minimum interval setting enforces a server-side delay between AI image
questions. Camera processing can be disabled; when disabled, camera startup
and image analysis endpoints are blocked. Image analysis still requires the
existing per-image consent. Analysis history is off by default. If enabled,
the app stores only the latest 100 question/answer text entries (including OCR
text), never images. History does not become AI context and remains on the
device until explicitly cleared. Reset Settings restores preference defaults
but does not erase saved history.

The object-confidence threshold can be set and saved, but the vision-language
model does not expose calibrated per-object confidence scores. The setting is
retained for compatibility and does not filter model descriptions.

## Privacy, security, and data deletion

The camera is requested only after the user activates Start Assistant/Start
Camera or explicitly says “Start camera” using the consented push-to-talk
control. A captured still is kept in the current page until the user checks the
image consent box and explicitly submits an image question or OCR request.
Images may be held temporarily in browser and server memory while processing,
but Project SEE does not write raw images to files or SQLite. Use **Clear image and
conversation** or close the tab to remove the current page's image.

Image questions and translations go to Ollama on this device only; remote
Ollama addresses are rejected. Tesseract OCR runs locally. Optional voice
commands use the browser's push-to-talk speech-recognition API only after a
consent checkbox and user action. Depending on the browser, its recognition
provider may process microphone audio outside Project SEE. Audio is not sent to
the Project SEE server or stored by the app. Speech synthesis uses
browser/operating-system voices, which may have provider-specific privacy
practices. Downloading Ollama/model software requires internet access, but
camera images are not sent to its download service. Review the separate
Ollama installation's retention and logging behavior for your environment.

SQLite stores preferences and, only when enabled, up to 100 question/answer
text entries. **Clear History** removes those entries. **Delete Saved Data**
removes history, resets preferences to defaults, and clears cached answer and
task results; a running analysis must finish before this action can proceed.
Task results are returned once or expire after five minutes. Successful exact
repeat-answer caching lasts at most 60 seconds and keeps only an image digest
and text, never the image. The SQLite schema/database file remains so the app
can start with defaults. SQLite secure deletion is enabled for app-managed
removals, but this is not a forensic secure-erasure guarantee.

The Flask server binds to `127.0.0.1`, rejects non-loopback clients/hosts and
cross-origin API requests, applies restrictive browser security headers, and
disables API caching. Uploaded images must decode successfully and be no larger
than 5 MB, 4096 pixels per side, or 16 megapixels. The app has no user accounts
or API keys because it is a single-user local prototype; local processes on the
same device remain within its trust boundary. Do not expose it to a LAN or the
public internet. A network deployment would require authentication, HTTPS, and
a separate security review.

There are no hosted AI API keys in the current configuration. Ollama model and
residency options (`OLLAMA_MODEL`, `OLLAMA_BASE_URL`, `OLLAMA_KEEP_ALIVE`,
`OLLAMA_TIMEOUT_SECONDS`), the OCR executable (`TESSERACT_CMD`), and the
database location (`PROJECT_SEE_DATABASE`) are configured through environment
variables. Remote model addresses remain blocked for privacy. Never commit
credentials or secrets to source code; any future provider credentials must
also be supplied through environment variables.

The settings page also lets you choose the maximum dimension of captured stills
(480, 720, 960, or 1280 pixels). The default remains 1280 px to preserve the
existing image detail. Lower settings reduce upload and encoding work, but can
make small objects and text harder to identify. The app does not stream or
upload live camera frames; it sends a single still only after capture, consent,
and an explicit analysis action.

## Performance and local model behavior

Vision analysis runs in one background worker so a slow model response does not
hold the Flask request open. The browser displays queued/running status and
polls the task result. Only one vision task runs at a time, keeping inference
bounded on resource-limited computers. The existing analysis interval is still
enforced. Exact repeats of the same image, question, conversation context, and
languages may reuse a result for up to 60 seconds; the bounded in-memory cache
stores a one-way image digest and answer text, not the image itself.

The Flask process does not load model weights. Ollama manages model residency;
requests explicitly use `OLLAMA_KEEP_ALIVE=5m` by default so the model can be
reused between nearby requests. Set this environment variable to a shorter
duration (or `0` to unload after a response) if memory is tight, or longer if
memory permits. `OLLAMA_TIMEOUT_SECONDS` sets the total vision-and-translation
time budget (default 120 seconds; allowed range 1–120).

For a reproducible browser-side comparison, a generated high-detail 1920×1080
test frame encoded as JPEG at quality 0.82 produced about 519 KB at the current
1280 px setting in the baseline run. Selecting 720 px produced about 166 KB and
took about 32 ms to scale/encode in the follow-up run, versus about 52 ms at
1280 px (about 68% fewer bytes). This is a synthetic-frame measurement, not a
camera or model benchmark; smaller images trade detail for lower transfer and
encoding cost. Ollama was unavailable during this work, so live inference
latency could not be measured.

## Accessibility controls

- Use **Tab** and **Shift+Tab** to move through controls; **Enter** or **Space**
  activates buttons and toggles. A skip-to-content link is first in the tab order.
- **Alt+Shift+C** starts or pauses the assistant/camera, **Alt+Shift+R** reads
  text from the captured image (after consent), and **Alt+Shift+P** repeats the
  most recent spoken message. Shortcuts are ignored while focus is in an input,
  text area, select, or editable region.
- Settings include text sizes from 18–28 px, high contrast, and an option for
  brief spoken action confirmations. These preferences are saved in this
  device's local SQLite database; speech output can be stopped at any time.
- Controls expose labels and live status updates for assistive technology.
  Camera access starts only on request. Microphone recognition is one command
  at a time, requires separate consent, and is never always-on.
- In **Voice commands (push-to-talk)**, check microphone consent and press
  **Listen for one command**. Supported commands include “Start camera,”
  “Stop camera,” “Describe my surroundings,” “What objects are in front of
  me?,” and “Read this text.” Camera startup still uses the saved privacy
  setting and browser permission. Image analysis and OCR still require a
  captured still and the separate image-consent checkbox. Recognition depends
  on browser support and may use a browser-managed service.

## Set up local OCR

Install Tesseract OCR for Windows and ensure `tesseract.exe` is on `PATH`.
Install the `eng`, `tel`, and `hin` trained-data files to enable English,
Telugu, and Hindi recognition. Select the corresponding language in Settings.
The language files are available from the
[official Tesseract data repository](https://github.com/tesseract-ocr/tessdata).
The app checks the selected language against Tesseract's installed language
list and reports missing language data instead of silently switching.

If Tesseract is not on `PATH`, set its executable path before starting Flask:

```powershell
$env:TESSERACT_CMD = "C:\Program Files\Tesseract-OCR\tesseract.exe"
& $env:TESSERACT_CMD --list-langs
```

The “Read text from image” action uses Tesseract locally and needs no Ollama
translation. Other image questions that request text use the vision model and
may be less accurate than the dedicated OCR action.

## Requirements

- Windows 10 or later
- Python 3.10 or later
- Pillow (installed from `requirements.txt` for image decoding and dimension checks)
- A recent browser and a camera for the optional preview
- Tesseract OCR for the dedicated “Read text” action
- [Ollama for Windows](https://ollama.com/download)
- A vision-language model and enough memory to run it (the default is
  `qwen2.5vl:3b`)

## Set up the local vision model

Install and start Ollama, then in a separate PowerShell terminal download the
default vision model:

```powershell
ollama pull qwen2.5vl:3b
ollama list
```

Keep Ollama running while Project SEE is in use. The app checks Ollama's local
model list and reports when the service or configured model is unavailable.
To use another compatible Ollama vision model, set its exact installed name
before starting Flask:

```powershell
$env:OLLAMA_MODEL = "your-vision-model:tag"
```

Model quality and response time depend on the selected model and computer.
This project uses the Ollama local chat API with the captured image. It does
not send images to a hosted AI API.

## Run in VS Code on Windows

Open the project folder in VS Code, then open **Terminal → New Terminal** and
run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

If PowerShell prevents environment activation, either enable activation for
your user according to your organization's policy, or run the environment's
Python directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Open <http://127.0.0.1:5000> in your browser. Stop the server with `Ctrl+C`.
Use the camera button only in a controlled indoor test, with a sighted safety
partner.

Do not open `frontend/index.html` with VS Code Live Server. Live Server uses a
separate static-only origin (often port 5500), so it cannot serve the Flask API
or the `/assets/...` URLs. The Flask server serves the page, stylesheets,
scripts, favicon, and API routes together at port 5000.

## Camera and local-service troubleshooting

- **Camera permission:** Open the app at `http://127.0.0.1:5000` or
  `http://localhost:5000`, allow camera access when Chrome or Edge prompts, and
  check the browser's site-permission controls if access was previously
  blocked. Close applications such as Teams, Zoom, or Camera that may already
  be using the webcam. Start and stop access with the on-page controls.
- **Ollama unavailable:** Start the Ollama Windows application and verify its
  local API is responding. If the required model is missing, run
  `ollama pull qwen2.5vl:3b` in PowerShell, then refresh Project SEE. The
  dashboard reports the actual connection/model status and will not produce
  an image answer when Ollama is unavailable.
- **Tesseract unavailable:** Install Tesseract OCR and the required `eng`,
  `tel`, or `hin` language data. Project SEE searches `PATH` and the standard
  Windows installation folders. If installed elsewhere, set
  `TESSERACT_CMD` to the full `tesseract.exe` path before starting Flask.
  `/api/health` reports whether Tesseract and supported language data can
  actually be used.
- **Old service still on port 5000:** Stop the earlier Flask process with
  `Ctrl+C` in its original terminal, start `python app.py` from this project
  folder, and reload the page. A current server should return JSON from
  `/api/settings` and report `smart-assistant` from `/api/health`.

The automated tests verify Flask routes, asset MIME types, database
connectivity, service-error reporting, and input validation. They cannot grant
camera permission or certify a physical webcam; test those manually in Chrome
or Edge on the same device.

## Test

With the virtual environment active:

```powershell
python -m unittest discover -s tests -v
```

The tests verify that the dashboard and settings page are served, settings
persist and validate in SQLite, and reset, camera-processing privacy, opted-in
text-only history, and the server-side analysis interval work. They also check
image consent, background task status/concurrency/error reporting, and
vision-service routing. Privacy tests cover loopback/host/origin restrictions,
no-store/security headers, malformed and oversized images, hidden internal
errors, and Delete Saved Data behavior.
Settings tests include an existing-database migration for the new resolution
preference; vision tests cover bounded repeat-result reuse and configurable
Ollama residency/timeouts. OCR tests verify that each selected
language maps to the matching installed Tesseract data and that missing
language packs fail explicitly.

For a browser accessibility smoke test, navigate using only **Tab**,
**Shift+Tab**, **Enter**, and **Space**; try each shortcut; change text size and
high contrast and reload to confirm the preferences persist. Confirm that
shortcuts do nothing while a text field is focused and that screen-reader
status messages update when camera and speech controls change.

## Project layout

```text
Project SEE/
├── app.py
├── database.py
├── drishti.db (created automatically; ignored by Git)
├── backend/
│   ├── __init__.py
│   ├── user_settings.py
│   ├── vision_assistant.py
│   └── text_recognition.py
├── requirements.txt
├── README.md
├── frontend/
│   ├── favicon.svg
│   ├── index.html
│   ├── settings.html
│   ├── style.css
│   ├── script.js
│   └── settings.js
└── tests/
    ├── test_app.py
    ├── test_vision_assistant.py
    └── test_text_recognition.py
```

The SQLAlchemy models create the `Users`, `AnalysisHistory`, `AppSettings`, and
`ActivityLogs` tables automatically on first startup. Analysis records contain
only text summaries and are saved only when history saving is enabled. The
dashboard and History page show the result of a live SQLite connection test.

The application is served with Flask and its existing HTML/JavaScript
interface; it is not a Streamlit application. The `/history` page displays only
real saved analysis records and its Clear History button removes them.

## Safety and privacy

- Initial development and evaluation are indoor-only and supervised.
- The prototype does not decide whether a path or road is safe.
- Do not use it as a mobility aid or for independent navigation.
- Camera images stay in page memory and are never saved to SQLite. Optional
  analysis history stores text only, on-device, after the user enables it.
  Clear history from the settings page at any time.
- A future feature must disclose external processing and obtain appropriate
  consent before sending camera images or audio outside the device.
- Keep ambient sound audible; this prototype does not continuously speak.

## Planned development stages

1. Foundation, dashboard, camera preview, and basic status (current).
2. Validate local vision-model answers on defined indoor scenes.
3. Add a dedicated object detector and validate OCR accuracy, with explicit
   confidence/uncertainty handling.
4. Carefully bounded indoor guidance, followed by supervised accessibility
   and safety validation.
#   p r o j e c t - S E E  
 #   p r o j e c t - S E E  
 