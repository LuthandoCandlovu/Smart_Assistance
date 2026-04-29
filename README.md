<div align="center">

<!-- Animated SVG Banner -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f0c29,50:302b63,100:24243e&height=200&section=header&text=Hey%20Luthando%20%F0%9F%A4%96&fontSize=55&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=AI%20Voice-Controlled%20Context-Aware%20Assistant&descAlignY=58&descSize=18&descColor=a78bfa" width="100%"/>

<!-- Typing animation -->
<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3000&pause=800&color=A78BFA&center=true&vCenter=true&multiline=true&width=600&height=100&lines=%22Hey+Luthando%2C+remind+me+to+study%22;Your+assistant+understands+%E2%80%94+and+talks+back.;Built+with+%E2%9D%A4%EF%B8%8F+by+Luthando+Candlovu" alt="Typing SVG" />
</a>

<br/>

<!-- Animated Badges -->
<p>
  <img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/FastAPI-0.100+-009688?style=for-the-badge&logo=fastapi&logoColor=white"/>
  <img src="https://img.shields.io/badge/React%20Native-0.76-61DAFB?style=for-the-badge&logo=react&logoColor=black"/>
  <img src="https://img.shields.io/badge/spaCy-NLP-09A3D5?style=for-the-badge&logo=spacy&logoColor=white"/>
  <img src="https://img.shields.io/badge/Voice-Web%20Speech%20API-FF6B35?style=for-the-badge&logo=googlechrome&logoColor=white"/>
</p>
<p>
  <img src="https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/PRs-Welcome-brightgreen?style=for-the-badge&logo=github"/>
  <img src="https://img.shields.io/badge/Status-Active-success?style=for-the-badge&logo=statuspage"/>
  <img src="https://img.shields.io/github/stars/LuthandoCandlovu/Smart_Assistance?style=for-the-badge&color=FFD700&logo=github"/>
</p>

---

<!-- Demo GIF -->
<img src="https://media.giphy.com/media/3oKIPnAiaMCws8nOsE/giphy.gif" width="600" alt="Voice Assistant Demo" style="border-radius: 12px;"/>

<br/><br/>

</div>

---

## 🌟 What is Hey Luthando?

> A **context-aware, voice-activated AI assistant** that doesn't just answer — it *anticipates*. Say **"Hey Luthando"** and watch it adapt to your time of day, your habits, and your life. It talks back, learns your routine, and proactively nudges you before you even ask.

---

## ✨ Feature Showcase

<div align="center">

| Feature | Description | Status |
|:-------:|:-----------:|:------:|
| 🎤 **Wake Word** | Hands-free activation via *"Hey Luthando"* | ✅ Live |
| 🧠 **NLP Engine** | Intent recognition + entity extraction with spaCy | ✅ Live |
| 🔔 **Proactive Mode** | *"You usually study now — want to start?"* | ✅ Live |
| 💬 **Chat History** | Full conversational UI with voice output | ✅ Live |
| 🌍 **Weather** | Real-time weather data via external API | ✅ Live |
| 📱 **PWA Ready** | Works on mobile as a Progressive Web App | ✅ Live |
| 🔐 **Voice Auth** | Speaker identification & authentication | 🔜 Soon |
| 🏠 **Smart Home** | Mock smart home device integration | 🔜 Soon |

</div>

---

## 🏗️ System Architecture

```mermaid
flowchart TB
    subgraph Client["🌐 Client Layer"]
        direction LR
        User["👤 User"]
        Browser["🖥️ Browser\nFrontend"]
        TTS["🔊 Text-to-Speech\nWeb Speech API"]
        STT["🎙️ Speech-to-Text\nWeb Speech API"]
        Wake["⚡ Wake Word\nannyang.js"]
    end

    subgraph Backend["🐍 Backend Layer (FastAPI)"]
        direction LR
        API["🔌 REST API\n/api/chat"]
        NLP["🧠 NLP Engine\nspaCy"]
        Context["⚙️ Context Engine\nTime + Habits"]
        Suggest["💡 Proactive\nSuggestion Service"]
    end

    subgraph Storage["💾 Storage Layer"]
        Habits["📁 habits.json"]
        Timestamps["⏱️ timestamps.json"]
    end

    subgraph External["🌍 External Services"]
        Weather["🌦️ Weather API"]
    end

    User -->|"Hey Luthando..."| Wake
    Wake --> STT
    STT -->|"transcribed text"| Browser
    Browser -->|"POST /api/chat"| API
    API --> NLP
    NLP --> Context
    Context --> Habits
    Context --> Suggest
    Suggest --> Timestamps
    API -->|"weather intent"| Weather
    API -->|"JSON response"| Browser
    Browser --> TTS
    TTS -->|"voice output"| User

    style Client fill:#1a1a2e,stroke:#a78bfa,color:#fff
    style Backend fill:#16213e,stroke:#06b6d4,color:#fff
    style Storage fill:#0f3460,stroke:#f59e0b,color:#fff
    style External fill:#1a1a2e,stroke:#10b981,color:#fff
```

---

## 🔄 Request Lifecycle

```mermaid
sequenceDiagram
    actor 👤 User
    participant 🎙️ STT as Speech-to-Text
    participant ⚡ Wake as Wake Word Engine
    participant 🐍 API as FastAPI Backend
    participant 🧠 NLP as spaCy NLP
    participant ⚙️ CTX as Context Engine
    participant 🔊 TTS as Text-to-Speech

    👤 User->>⚡ Wake: "Hey Luthando, remind me to study"
    ⚡ Wake->>🎙️ STT: Activate listening
    🎙️ STT->>🐍 API: POST { text: "remind me to study" }
    🐍 API->>🧠 NLP: Parse intent & entities
    🧠 NLP-->>🐍 API: { intent: "reminder", entity: "study" }
    🐍 API->>⚙️ CTX: Check time + habits
    ⚙️ CTX-->>🐍 API: Evening slot, habit match ✅
    🐍 API-->>🎙️ STT: { response: "Reminder set! You usually study now 📚" }
    🎙️ STT->>🔊 TTS: Speak response
    🔊 TTS->>👤 User: 🔊 Voice reply
```

---

## 🚀 Getting Started

### Prerequisites

```bash
# Make sure you have these installed
python >= 3.9
node >= 18.0 (optional, for React Native)
Chrome or Edge browser (for Web Speech API)
```

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/LuthandoCandlovu/Smart_Assistance.git
cd Smart_Assistance
```

### 2️⃣ Backend Setup (Python + FastAPI)

```bash
cd backend

# Create & activate virtual environment
python -m venv venv
source venv/bin/activate          # 🐧 Linux / macOS
# .\venv\Scripts\Activate.ps1    # 🪟 Windows PowerShell

# Install dependencies
pip install -r requirements.txt

# Download the spaCy English model
python -m spacy download en_core_web_sm

# 🚀 Launch the server
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

> ✅ Backend running at **http://localhost:8000**  
> 📖 API docs available at **http://localhost:8000/docs**

### 3️⃣ Frontend Setup

```bash
# No build step needed! Just open the file:
open frontend.html          # macOS
start frontend.html         # Windows
xdg-open frontend.html      # Linux
```

> ⚠️ **Use Chrome or Edge** for full Web Speech API support. Firefox has limited support.  
> 🎤 Grant microphone access when prompted.

---

## 🧠 Tech Stack Deep Dive

<div align="center">

```
┌─────────────────────────────────────────────────────────────────┐
│                      🤖 Hey Luthando Stack                       │
├────────────────────┬────────────────────┬───────────────────────┤
│   🎤 VOICE LAYER   │   🐍 BACKEND        │   💾 DATA LAYER       │
│                    │                    │                       │
│  annyang.js        │  FastAPI (Python)  │  habits.json          │
│  Web Speech API    │  spaCy NLP         │  timestamps.json      │
│  TTS Synthesis     │  Context Engine    │  (JSON flat-file DB)  │
│  Wake Word Detect  │  Proactive Poller  │                       │
├────────────────────┴────────────────────┴───────────────────────┤
│                     🌍 EXTERNAL SERVICES                         │
│              Weather API  ·  (Smart Home API – soon)            │
└─────────────────────────────────────────────────────────────────┘
```

</div>

| Component | Technology | Why? |
|-----------|------------|------|
| 🎤 Wake Word | `annyang.js` | Lightweight, browser-native, no server round-trip |
| 🗣️ Speech-to-Text | Web Speech API | Zero latency, no API cost, runs on-device |
| 🧠 NLP | `spaCy` (Python) | Fast, accurate, great entity recognition |
| ⚡ Backend | `FastAPI` | Async Python, auto-generated API docs, blazing fast |
| 🔊 Text-to-Speech | Web Speech API | Native browser TTS, multi-voice support |
| 💾 Storage | JSON files | Simple, portable, zero-dependency persistence |

---

## 📁 Project Structure

```
Smart_Assistance/
│
├── 📂 backend/
│   ├── 🐍 app.py                 # FastAPI application entry point
│   ├── 🧠 nlp_engine.py          # spaCy NLP processing
│   ├── ⚙️  context_engine.py      # Time + habit context logic
│   ├── 💡 proactive.py           # Proactive suggestion service
│   ├── 📁 data/
│   │   ├── 📄 habits.json        # Learnt user habits
│   │   └── ⏱️  timestamps.json    # Last suggestion times
│   └── 📋 requirements.txt
│
├── 🌐 frontend.html              # Single-file frontend (HTML + JS + CSS)
├── 📸 screenshots/
├── 🎬 demo.gif
└── 📖 README.md
```

---

## 🎬 Demo

<div align="center">

<img src="https://media.giphy.com/media/26AHONQ79FdWZhcy0/giphy.gif" width="500" alt="Smart Assistant Demo"/>

**Try these commands after saying "Hey Luthando":**

| 🗣️ Say this... | 🤖 It does this... |
|:---:|:---:|
| *"Remind me to study tonight"* | Sets a contextual reminder |
| *"What's the weather?"* | Fetches real-time weather |
| *"How are you?"* | Casual, personality-driven chat |
| *"What should I do now?"* | Proactive habit-based suggestion |

</div>

---

## 🔮 Roadmap

```mermaid
gantt
    title Hey Luthando — Development Roadmap
    dateFormat  YYYY-MM
    section ✅ Done
    Wake word detection        :done, 2024-01, 2024-02
    NLP intent recognition     :done, 2024-02, 2024-03
    Proactive suggestions      :done, 2024-03, 2024-04
    PWA support                :done, 2024-04, 2024-05
    section 🔜 In Progress
    Voice authentication       :active, 2024-06, 2024-08
    Push notifications         :active, 2024-07, 2024-09
    section 🌟 Planned
    Full offline mode (Whisper):  2024-09, 2024-11
    Smart home integration     :  2024-10, 2025-01
    React Native mobile app    :  2024-11, 2025-02
    Multi-language support     :  2025-01, 2025-04
```

---

## 🤝 Contributing

<div align="center">

**Contributions are what make the open-source community amazing! 🚀**

</div>

1. **Fork** the repo
2. **Create** your feature branch: `git checkout -b feature/AmazingFeature`
3. **Commit** your changes: `git commit -m 'Add some AmazingFeature'`
4. **Push** to the branch: `git push origin feature/AmazingFeature`
5. **Open** a Pull Request 🎉

<details>
<summary>📋 Contribution Guidelines</summary>

- Follow PEP 8 for Python code
- Keep components small and focused
- Write clear commit messages
- Test your changes in Chrome and Edge
- Update the README if you add new features

</details>

---

## 📊 Stats

<div align="center">

![GitHub Stats](https://github-readme-stats.vercel.app/api?username=LuthandoCandlovu&show_icons=true&theme=tokyonight&hide_border=true&bg_color=0d1117&title_color=a78bfa&icon_color=06b6d4)

![Top Languages](https://github-readme-stats.vercel.app/api/top-langs/?username=LuthandoCandlovu&layout=compact&theme=tokyonight&hide_border=true&bg_color=0d1117&title_color=a78bfa)

</div>

---

## 📄 License

```
MIT License — © 2024 Luthando Candlovu

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software... (you know the rest 😄)
```

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:24243e,50:302b63,100:0f0c29&height=120&section=footer&animation=fadeIn" width="100%"/>

**Made with 🎤 voice, 🧠 intelligence, and ❤️ by Luthando Candlovu**

[![GitHub](https://img.shields.io/badge/GitHub-LuthandoCandlovu-181717?style=for-the-badge&logo=github)](https://github.com/LuthandoCandlovu)

*⭐ Star this repo if Hey Luthando impressed you!*

</div>
