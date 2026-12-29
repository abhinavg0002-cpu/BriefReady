# BriefReady release patch
Copy into the existing project. Keep the current Python files and .env. The compiled HTML needs no Node installation. Start with Start-BriefReady.bat and hard refresh.

For source changes run node check.mjs and node stress.mjs, then node build.cjs with project dependencies installed. The 30 synthetic cases check local status sequences and exact evidence offsets. These cases guided the fixes. Test fresh inputs before making accuracy claims.

## Optional container
From the full project with Docker Compose installed, stop the Windows server and run docker compose up --build -d
Check docker compose ps and http://127.0.0.1:5050/health then open http://127.0.0.1:5050
Stop with docker compose down. Keep the named volume. This starts a separate database. Existing Windows accounts stay on Windows.
Compose passes the two cloud provider settings from .env. Remove keys for local rules only. Only enable providers approved for client data. Ollama on the Windows host and local Whisper are not wired to this container. OCR uses Linux Tesseract.
For hosting use one instance with persistent storage mounted at /data and writable by studio. Terminate HTTPS at the host reverse proxy and set HTTPS_ONLY=1 for HTTPS. Set provider secrets in host settings. Never publish .env, instance, databases or account data. Verify signup, save, restart, login and reopen before sharing. Container build and cloud deployment still require testing.
