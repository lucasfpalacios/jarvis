# 🎙️ Jarvis - Personal Voice Assistant System by Lucas Palacios

A seamless macOS automation and voice recognition assistant designed and built by **Lucas Palacios** to streamline daily workflows entirely hands-free.

## 🚀 Features

1. **Continuous Background Listening:** Uses background threads and microphone calibration to continuously monitor for the set wake phrase ("Hola Jarvis").
2. **Contextual AI Voice Responses:** Leverages deep-learning Microsoft Edge Neural Voices (_es-MX-JorgeNeural_) to dynamically greet depending on the time of the day.
3. **Automated Workspace Orchestration:** Utilizing native `osascript` (AppleScript) and macOS subsystem bindings, the assistant:
   - Launches a customized Youtube music playlist.
   - Bootstraps the work environment by opening **Claude**, **Microsoft Outlook**, and **WhatsApp**.
   - Automatically sizes and docks running applications side-by-side on the screen for maximum productivity.

## 🛠️ Built With

- **Python 3.9+** as the core engine.
- `SpeechRecognition` combined with Google Speech APIs.
- `edge-tts` for high-quality, distortion-free Text-to-Speech models.
- Native `osascript` bindings for window management.

## 📦 Installation

To replicate this environment on a macOS machine:

```bash
# 1. Install core audio library capabilities for macOS
brew install portaudio

# 2. Install dependencies on your environment
pip install SpeechRecognition pyaudio edge-tts
```

## 💻 Usage

Jarvis is designed to be completely silent and out-of-the-way. 

Ensure you have granted **Microphone Permissions** to your Terminal application in _System Preferences > Privacy & Security > Microphone_.

Run the script locally:
```bash
python3 bienvenido_jarvis.py
```

---
*Architected and developed with ☕ by **Lucas Palacios***
