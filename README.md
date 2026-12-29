# BriefReady

**Turn unclear client requests into actionable, evidence-backed project briefs.**

BriefReady is a hackathon prototype for freelancers, agencies and development teams. It extracts requirements from client messages and attachments, highlights what is confirmed, uncertain or excluded, and helps people resolve missing details before work begins.

## What it does

- Accepts text, TXT, DOCX, PDF, images (English OCR) and short voice notes or uploaded audio when speech transcription is configured.
- Links each extracted requirement to the wording in the client request and allows manual corrections.
- Flags ambiguous commitments, competing details, missing information and possible scope changes.
- Generates client clarification drafts for email or WhatsApp.
- Separates priority from confirmation and tracks delivery tasks.
- Compares saved versions and exports team or client briefs as Markdown or printable PDFs.
- Provides local accounts, saved briefs, editable input, light/dark themes and reduced-motion settings.

## How it works

```mermaid
flowchart TD
 A[Client request] --> B[Review text and attachments]
 B --> C[Flask intake and analysis]
 C --> D[Optional AI providers]
 D --> E[Validate classified fragments]
 C --> F[Local rules and evidence]
 E --> F
 F --> G[Scope review and clarification]
 G --> H[Saved versions and comparison]
 H --> I[Delivery checklist and PDF]
```

Configured providers are tried automatically in order: Gemini, Groq and local Ollama. The browser applies local rules even if every model fails. Evidence checks source wording and a human reviews the result. The prototype uses rules and existing models without training a new classifier.

## Quick start

Clone this repository and run from its root on Windows (Python 3.12 or 3.13 recommended).

```powershell
.\Start-BriefReady.bat
```

Open http://127.0.0.1:5050. Create a test account and build a brief. The compiled frontend is included, so Node is unnecessary to run the release. The first run installs Python dependencies.

Optional AI setup:

```powershell
.\Configure-AI.bat
```

Leave cloud settings blank for local-rule mode. Configure only providers authorized to receive client text. Install Tesseract for image OCR and configure Groq transcription or local Whisper for audio. See [SETUP.md](SETUP.md) for detailed setup, tests and limits.

## Demo and validation

- [Judge walkthrough](DEMO.md)
- [Release notes and deployment](RELEASE.md)
- `node check.mjs` and `node stress.mjs` exercise the local classifier, including 30 challenge cases used to guide improvements.
- `python test.py` checks the API and example extraction with simulated audio.
- `python test_routing.py` checks provider routing and validation with mocks.
- `python flow.py` and `python review_flow.py` exercise browser workflows.

Tests cover specific examples. They do not establish general classification accuracy or production reliability.

## Technology

React, JavaScript, Python, Flask, Waitress, SQLite, Tesseract OCR, optional Gemini/Groq/Ollama and optional speech transcription. Docker and Compose configuration are included for single-instance deployment. Use HTTPS, persistent storage and host-managed secrets for hosting. The app is a demonstration build with limitations documented in [SETUP.md](SETUP.md). Do not use confidential production data.

## Team

| Member | Responsibility |
| --- | --- |
| Apoorva Lakkakula | Team Leader & AI Developer — core analysis, Gemini integration, classification, ambiguity detection and question generation |
| Abhinav Gunda | Backend Developer — Flask, APIs, evidence verification and validation |
| Shrujana Katkuri | Frontend & UI/UX Developer — React, dashboard and editable briefs |
| Yamini Koritala | Architecture & Integration — architecture, integration, deployment and documentation |

These are planned team responsibilities. The team should document actual contributions in the submission. ChatGPT/Codex assisted development, testing and documentation. Third-party notices are included.
