# <p align="center">Personify AI</p>

<p align="center">
  <img src="https://res.cloudinary.com/datfjlguq/image/upload/v1797577888/eaxysssuclnb8etwhb3o.png" width="150" alt="Persona AI Logo">
</p>

<p align="center">
  <strong>Your AI. Your Avatar. Your Conversation.</strong>
</p>

<p align="center">
  An open-source, browser-based conversational AI avatar powered by Google Gemini, Piper TTS, and Talking Avatar.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/AI-Gemini-4285F4?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Gemini">
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="MIT License">
</p>

---
## 🎬 Demo

<p align="center">
  <a href="https://res.cloudinary.com/datfjlguq/video/upload/v1797599411/ucbim9zfdjg8aayi1tzd.mp4">
    <img src="https://res.cloudinary.com/datfjlguq/video/upload/so_2,f_jpg,w_1000/v1797599411/ucbim9zfdjg8aayi1tzd.mp4" width="85%" alt="Persona AI Demo">
  </a>
---

## ✨ Features

- 🤖 **AI Conversations** — Intelligent responses powered by Google Gemini.
- 🗣️ **Text-to-Speech** — Natural speech synthesis using Piper.
- 👤 **Talking Avatar** — An animated avatar rendered directly in your browser.
- 🌐 **Browser-Based** — Access your AI avatar through a web interface.
- 🎙️ **Custom Voices** — Support for different Piper voice models.

## ⚙️ Requirements

- Python 3.10 or newer (for local development).
- A Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey).
- Internet connection for Gemini and browser-loaded assets.

## 🚀 Deploy to Vercel

Get Persona AI online in just a few steps.

### 1. Upload to GitHub

Upload the complete project to a GitHub repository.

**Important:** Never upload your `.env` file or expose your API key.

### 2. Import into Vercel

1. Visit [Vercel](https://vercel.com/).
2. Click **Add New → Project**.
3. Import your GitHub repository.
4. Keep the Root Directory set to the repository root.

### 3. Add Environment Variables

Before deploying, add your Gemini API key.

Go to **Project Settings → Environment Variables** and add:

| Variable | Value |
|---|---|
| `GEMINI_API_KEY` | Your Gemini API key |

Select the environments where you want the variable available.

### 4. Deploy

Click **Deploy** and wait for the build to finish.

<p align="center">
  <strong>🎉 You're good to go!</strong>
  <br>
  Open your deployment URL and start chatting with Persona AI.
</p>

## 💻 Run Locally

Prefer running Persona AI on your own machine?

### 1. Clone the Repository

```bash
git clone https://github.com/sawwqib2/Personify.ai.git
cd Personify.ai
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your-gemini-api-key
PIPER_MODEL=voice_models/en_US-lessac-medium.onnx
```

Replace `your-gemini-api-key` with your actual API key.

### 4. Start the Application

Run the project's Python entry point to launch Persona AI.

## 🎙️ Custom Piper Voices

You can use different Piper voices in Persona AI.

1. Download your preferred Piper `.onnx` voice model.
2. Download its matching `.onnx.json` configuration.
3. Place both files inside the `voice_models/` directory.
4. Update `PIPER_MODEL` in your `.env` file.

Example:

```env
PIPER_MODEL=voice_models/your-voice.onnx
```

## 🔗 Third-Party Services

Persona AI uses the following technologies and services:

- [Google Gemini](https://ai.google.dev/) — AI-generated responses.
- [Piper](https://github.com/rhasspy/piper) — Speech synthesis.
- [Talking Avatar](https://github.com/InterviewFlowAI/talking-avatar) — Browser-based avatar rendering.

Third-party services, software, and assets are subject to their respective licenses, terms, and availability.

## 📄 License

This project's original source code is released under the **MIT License**. See [LICENSE](LICENSE) for details.

Third-party dependencies, avatar assets, fonts, and voice models retain their respective licenses.

---
