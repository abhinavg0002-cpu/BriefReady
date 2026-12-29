# AI setup for Windows

This build includes all Round 2 files. Start-BriefReady.bat installs the core packages. Once installed, run Configure-AI.bat from the same folder. Choose only services authorised for your data. Enter keeps an existing setting, n disables a text provider and y enables it. The local .env file stores secrets as plain text. Keep it private. The local .env takes precedence when present. Use host-managed secrets for deployment. Do not distribute your working folder.

- Gemini uses a model ID or auto to discover a stable Flash model listed for your key. The discovery list does not guarantee available quota.
- Groq uses its own API key and a configurable model ID. Groq and xAI Grok are different services. Disabling Groq text routing does not disable an existing audio key. Audio still requires the upload consent box.
- Ollama uses the local service at 127.0.0.1 port 11434. Setup lists installed models, without installing anything. Use an installed local text model. A container has its own loopback interface, so host Ollama requires separate networking configuration.
- For local-only operation disable both cloud text providers. If you also disable Ollama, the app uses native JavaScript rules. No external model is needed for that mode.

Accept the optional live check to send a synthetic website and tentative payments example to each enabled text provider. Restart the server after changing settings. Build a brief and open How this was analysed under the source. A complete model response covers every input fragment. IDs are mapped back to the original text. Unknown IDs, unsupported categories, non-boolean uncertainty and mismatched quotes are rejected. If coverage is partial, the router tries the next enabled provider with the full request, retaining the best single response. Rules run on every fragment, even when no provider succeeds. A provider returning HTTP 429 or selected 5xx errors is skipped for 60 seconds in this server process. The routing deadline limits starting new attempts, not the duration of an already running call. Provider labels report annotations used and do not imply the result is correct.

Run python test_routing.py for simulated tests. Never run test suites with personal keys loaded. Use an unconfigured copy. Speech and image OCR setup is separate.

# BriefReady | Round 2 release

Read DEMO.md for a two-minute judge walkthrough. Use the full extracted folder. Standalone HTML cannot access the Flask API.

## Updating from V3.2
Stop the old server. Extract into a fresh directory. Optionally copy the previous instance/brief.sqlite and .env into the new project before launching to retain your accounts and provider settings. Never share those files. An existing database should be backed up first. Do not copy a virtual environment between directories.

## Local demo and provider checks
Start-BriefReady.bat installs the requirements and runs the setup check and Waitress on 127.0.0.1 port 5050. For an offline restart after installation, run from the project directory in PowerShell

    .\.venv\Scripts\python.exe -m waitress --listen=127.0.0.1:5050 app:app

To check installed dependencies without sending text, run

    .\.venv\Scripts\python.exe check_setup.py

To send a synthetic test message to each configured text provider, run the following. Provider usage may count against quotas.

    .\.venv\Scripts\python.exe check_setup.py --live

This check does not validate speech or vision. Voice requires the speech setup below. OCR recognises printed words, not visual design style. The demo needs neither API keys nor speech. The optional cloud provider configuration is server-wide. Only enable providers authorised for your input.

For deployment, use the included Dockerfile and mount persistent storage at /data. GET /health returns a readiness check without secrets. The source archive does not publish a site. This is a hackathon build. Keep it private until the hosting controls below are in place.

## Windows quick start
Stop any older BriefReady server with Ctrl+C. Open the current release in a separate folder. Open the folder containing app.py in VS Code. In PowerShell run

    .\Start-BriefReady.bat

Use Python 3.12 or 3.13. The first run requires internet to install packages. Keep the terminal open and visit http://127.0.0.1:5050. Do not use Live Server or double-click the HTML. The HTML is the compiled frontend for Flask. No Node installation is needed to run it.

This starts with a fresh account database. To preserve V2 accounts and versions, stop both apps, back up the old instance directory and copy its brief.sqlite into the new instance directory BEFORE first launch. Never overwrite an existing database. Sign in again. Guest browser drafts do not migrate.

## Demo
1. Click Lights on. Create a test account with a unique password. The email address is unverified.
2. Paste “Build a portfolio website using glassmorphism, bento grids, GSAP animations and a dark theme. It should look premium and load quickly.”
3. Attach a second message or document. Review and correct extracted text before Build brief. Source chips identify the relevant page or transcript segment. Corrections are saved as edited text. Original uploads are not archived.
4. Click highlights or quote buttons, edit classifications, review a reply in Questions, then copy, save Markdown or print to PDF from Brief.
5. Analysis creates a saved version. Review changes autosave after a pause. Save explicitly before closing. New brief starts fresh. Saved briefs supports search, rename and delete. Account settings include reduced motion, password changes and deletion.

## Inputs
Use UTF-8 TXT, DOCX paragraphs and tables, or a PDF with up to 12 pages. English OCR for JPG, PNG, WebP and PDF pages without embedded text requires Tesseract with English data. Install it separately on Windows. Set TESSERACT_CMD in .env if not on PATH or in Program Files. Docker includes OCR. Mixed text/image pages use the text layer only. OCR reads words, not inferred visual styles.
Maximum 11 MB per file, 24,000 total characters and 600 fragments. Add files one at a time. Use short audio notes under three minutes. Microphone recording requires localhost or HTTPS and browser permission.
For local speech install the optional package in PowerShell

    .\.venv\Scripts\python.exe -m pip install faster-whisper

Set WHISPER_MODEL=base in .env and restart. The first use downloads a model. Alternatively set GROQ_API_KEY and explicitly check audio permission before uploading a clip. Groq transcription uses whisper-large-v3-turbo. Without either option, use a pasted transcript.

## Intelligence and data
Copy .env.example to .env. Leave entries blank for rule-only analysis. Configure model IDs available to your account and their server API keys. Ollama requires a running local server and an already installed model named by OLLAMA_MODEL. Keys never belong in the React bundle.
Flask tries configured Gemini, Groq and Ollama in order. Each can receive the reviewed text. Provider failures may send the same text to another configured service. Use anonymised inputs. Unsupported AI quotes are discarded. React applies local rules, source offsets, ambiguity checks, numeric conflict detection and weighted questions. Provider hints assist classification. Coverage is a heuristic, not approval. Check compound requests, dates, negation and OCR manually. No custom model trained.
SQLite stores user records, password hashes, sessions and extracted versions. Version deletion does not remove other copies. Do not use for confidential production data. No email verification or forgotten-password recovery. Demo rate limits are in memory. Before public hosting add independently audited upload isolation, persistent limits, backup and retention controls, HTTPS and HTTPS_ONLY=1. Use a persistent writable disk for BRIEF_DB.

## Development and deployment
    npm ci
    node build.cjs
    node check.mjs
    python -m pip install reportlab playwright
    python -m playwright install chromium
    python test.py
    python flow.py

Tests require Tesseract and DejaVu Sans for the OCR fixture. Optional CHROME points to a Chromium executable. Tests use temporary databases. Docker example for local testing

    docker build -t briefready .
    docker run --rm -p 127.0.0.1:5050:5050 -v briefdata:/data briefready

Docker uses Waitress. Optional local speech is not bundled. AI provider routing and audio responses were mocked in tests. Docker, Windows launcher, live providers and real microphone transcription require environment-specific testing.

## Disclosure
ChatGPT/Codex generated code, test examples and documentation with user-provided design direction. Record actual teammate contributions and disclose AI assistance per event rules. No external training dataset.
