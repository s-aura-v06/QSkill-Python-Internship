# Aura AI Studio

A Flask web application powered by the Google Gemini API. It supports chat modes, text documents (PDF/DOCX/TXT), and image/video analysis through the Gemini Files API.

## Requirements

- Python 3.11 or newer (64-bit recommended)
- A Gemini API key from Google AI Studio
- Internet access for Gemini API calls and the frontend CDN libraries

## Windows setup (PowerShell)

1. Extract this ZIP to a folder you own, for example `C:\\Projects\\Aura_AI_Studio`.
2. Open PowerShell in that folder.
3. Run:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\\setup.ps1
   ```

4. Enter your Gemini API key when prompted. The script creates `.venv`, installs dependencies and creates `.env`.
5. Start the app with:

   ```powershell
   .\\start.ps1
   ```

6. Open `http://127.0.0.1:5000`.

The virtual environment is kept in the project folder. Run setup again only if dependencies are missing or you intentionally rebuild the environment.

## Manual setup

```powershell
py -3 -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and set `SECRET_KEY` and `GEMINI_API_KEY`, then run `python run.py`.

## Upload limits

- Up to 20 files per request
- 100 MB maximum per file
- 250 MB combined request upload limit
- Supported: PDF, DOCX, TXT, JPG, JPEG, PNG, WEBP, MP4, MOV, WEBM, MPEG, MPG, AVI

Empty files and unsupported extensions are rejected. Browser-side checks improve feedback; server-side checks are authoritative.

## Testing

```powershell
.\\.venv\\Scripts\\python.exe -m unittest discover -s . -p "test_*.py" -v
```

The tests use mocked Gemini generation for API-independent checks. They do not prove that a real Gemini account has quota or that a production deployment is reachable.

## Deployment notes

Use a production WSGI server, not Flask's development server. On Linux, install requirements and run for example:

```bash
gunicorn -w 2 -b 0.0.0.0:${PORT:-8000} run:app
```

Set `SECRET_KEY`, `GEMINI_API_KEY`, and `FLASK_DEBUG=false` in the hosting provider's environment settings. Set `COOKIE_SECURE=true` when HTTPS is enabled. Configure the host/proxy request body limit to at least the intended 252 MiB application limit. Large media uploads can take time and incur Gemini API usage.

## Security

- Never commit `.env` or share API keys.
- Rotate any API key that was previously included in an uploaded ZIP or exposed outside your machine.
- Uploaded media is sent to Google's Gemini API for analysis; do not upload confidential or sensitive material unless permitted.
- The app deletes temporary Gemini file resources after processing where the API allows it.
- Review hosting provider logs and retention settings before production use.

## Current limitations

- Chat history is held in the browser session memory and is lost on refresh/new chat; it is not stored in a database.
- The “Image Generation” mode currently provides image-related assistance and media analysis; it does not generate image files.
- Google Search / URL research helpers exist in the backend module but are not exposed as a dedicated UI workflow in this build.
- Production deployment is documented and configuration-ready, but must be verified on the chosen hosting provider with real credentials and a live URL.
