# Persona AI

Persona AI is an open-source browser-based conversational avatar. It uses Gemini for replies, Piper for speech synthesis, and Talking Avatar in the browser.

## Requirements

- Python 3.10 or newer
- A Gemini API key from Google AI Studio
- Internet access for Gemini and the browser-loaded avatar assets

## Run locally on Windows

From the project folder, run:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
New-Item -ItemType Directory -Force voice_models | Out-Null
.\.venv\Scripts\python -m piper_tts.download_voices en_US-lessac-medium --download-dir voice_models
Copy-Item .env.example .env
```

Open `.env`, replace `your-gemini-api-key` with your own key, then start the app:

```powershell
.\.venv\Scripts\python main.py
```

Visit [http://127.0.0.1:8000](http://127.0.0.1:8000). Chrome or Edge is recommended for microphone input; text chat is also available. The first spoken reply may take longer while Piper loads its voice model.

You can also enter a personal Gemini key in the app's Settings. That key is stored in the browser and sent to the backend with chat requests. Choose **Use app key** to clear it.

To use another Piper voice, download its `.onnx` model and matching `.onnx.json` configuration into `voice_models`, then set `PIPER_MODEL` in `.env` to the model path.

## Deploy to Vercel

1. Import this repository into Vercel with the project root set to the repository root.
2. Add `GEMINI_API_KEY` as a Vercel environment variable for the environments you use. Never commit your `.env` file or put the key in `vercel.json`.
3. Deploy. The build configuration installs dependencies and downloads the default Piper voice.

The Vercel function bundles the Piper voice model, which is about 60 MB. Vercel deployment limits and third-party service terms may apply.

## Third-party services and assets

This project calls Google's Gemini API and loads the Talking Avatar package, Three.js, and web fonts from third-party services. Those services have their own terms, availability, and usage limits. Piper voice models are downloaded separately and are subject to their own licenses; review the model license before redistributing a downloaded voice.

## License

The project code in this repository is released under the MIT License. See [LICENSE](LICENSE). Third-party software, fonts, avatar assets, and voice models retain their respective licenses.
