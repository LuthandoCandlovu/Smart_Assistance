<div align="center">

<!--  ══════════════════════════════════════════════════════════
      ANIMATED HEADER — Venom style with twinkling stars
      ══════════════════════════════════════════════════════════ -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://capsule-render.vercel.app/api?type=venom&color=0:0d0221,30:1a0533,60:0d1b4b,100:000d1f&height=280&section=header&text=Hey%20Luthando%20%F0%9F%A4%96&fontSize=62&fontColor=FFFFFF&fontAlignY=42&animation=twinkling&stroke=7C3AED&strokeWidth=2&desc=✦%20AI%20Voice-Controlled%20%E2%80%A2%20Context-Aware%20%E2%80%A2%20Proactive%20✦&descAlignY=62&descSize=17&descColor=C4B5FD"/>
  <img src="https://capsule-render.vercel.app/api?type=venom&color=0:0d0221,30:1a0533,60:0d1b4b,100:000d1f&height=280&section=header&text=Hey%20Luthando%20%F0%9F%A4%96&fontSize=62&fontColor=FFFFFF&fontAlignY=42&animation=twinkling&stroke=7C3AED&strokeWidth=2&desc=✦%20AI%20Voice-Controlled%20%E2%80%A2%20Context-Aware%20%E2%80%A2%20Proactive%20✦&descAlignY=62&descSize=17&descColor=C4B5FD" width="100%" alt="Hey Luthando Banner"/>
</picture>

<!-- ─── Animated Mic + Sound Wave SVG ─── -->
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 90" width="100%">
  <defs>
    <radialGradient id="glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#7C3AED" stop-opacity="0.4"/>
      <stop offset="100%" stop-color="#7C3AED" stop-opacity="0"/>
    </radialGradient>
    <filter id="blur"><feGaussianBlur stdDeviation="3"/></filter>
  </defs>
  <!-- Glow blob -->
  <ellipse cx="400" cy="45" rx="60" ry="40" fill="url(#glow)" filter="url(#blur)">
    <animate attributeName="rx" values="60;80;60" dur="2.5s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.6;1;0.6" dur="2.5s" repeatCount="indefinite"/>
  </ellipse>
  <!-- Microphone -->
  <rect x="392" y="18" width="16" height="26" rx="8" fill="#7C3AED"/>
  <path d="M382 38 Q382 54 400 54 Q418 54 418 38" fill="none" stroke="#A78BFA" stroke-width="2.5"/>
  <line x1="400" y1="54" x2="400" y2="66" stroke="#A78BFA" stroke-width="2.5"/>
  <line x1="390" y1="66" x2="410" y2="66" stroke="#A78BFA" stroke-width="2.5"/>
  <!-- Pulse rings -->
  <circle cx="400" cy="40" r="34" fill="none" stroke="#7C3AED" stroke-width="1.5" opacity="0">
    <animate attributeName="r" values="34;70;34" dur="2s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.9;0;0.9" dur="2s" repeatCount="indefinite"/>
  </circle>
  <circle cx="400" cy="40" r="34" fill="none" stroke="#A78BFA" stroke-width="1" opacity="0">
    <animate attributeName="r" values="34;70;34" dur="2s" begin="0.7s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.6;0;0.6" dur="2s" begin="0.7s" repeatCount="indefinite"/>
  </circle>
  <!-- Equalizer — LEFT -->
  <rect x="290" y="50" width="8" height="18" rx="4" fill="#7C3AED" opacity="0.7">
    <animate attributeName="height" values="18;32;10;26;18" dur="1.4s" repeatCount="indefinite"/>
    <animate attributeName="y" values="50;36;58;42;50" dur="1.4s" repeatCount="indefinite"/>
  </rect>
  <rect x="305" y="42" width="8" height="28" rx="4" fill="#9333EA" opacity="0.8">
    <animate attributeName="height" values="28;14;38;22;28" dur="1.1s" repeatCount="indefinite"/>
    <animate attributeName="y" values="42;56;30;46;42" dur="1.1s" repeatCount="indefinite"/>
  </rect>
  <rect x="320" y="46" width="8" height="22" rx="4" fill="#A78BFA" opacity="0.9">
    <animate attributeName="height" values="22;36;12;28;22" dur="1.6s" repeatCount="indefinite"/>
    <animate attributeName="y" values="46;32;56;40;46" dur="1.6s" repeatCount="indefinite"/>
  </rect>
  <rect x="335" y="38" width="8" height="32" rx="4" fill="#C4B5FD">
    <animate attributeName="height" values="32;18;42;24;32" dur="1.3s" repeatCount="indefinite"/>
    <animate attributeName="y" values="38;52;26;44;38" dur="1.3s" repeatCount="indefinite"/>
  </rect>
  <!-- Equalizer — RIGHT -->
  <rect x="457" y="38" width="8" height="32" rx="4" fill="#C4B5FD">
    <animate attributeName="height" values="32;20;44;16;32" dur="1.5s" repeatCount="indefinite"/>
    <animate attributeName="y" values="38;50;24;52;38" dur="1.5s" repeatCount="indefinite"/>
  </rect>
  <rect x="472" y="46" width="8" height="22" rx="4" fill="#A78BFA" opacity="0.9">
    <animate attributeName="height" values="22;38;12;30;22" dur="1.2s" repeatCount="indefinite"/>
    <animate attributeName="y" values="46;30;56;38;46" dur="1.2s" repeatCount="indefinite"/>
  </rect>
  <rect x="487" y="42" width="8" height="28" rx="4" fill="#9333EA" opacity="0.8">
    <animate attributeName="height" values="28;12;36;20;28" dur="1.7s" repeatCount="indefinite"/>
    <animate attributeName="y" values="42;58;32;48;42" dur="1.7s" repeatCount="indefinite"/>
  </rect>
  <rect x="502" y="50" width="8" height="18" rx="4" fill="#7C3AED" opacity="0.7">
    <animate attributeName="height" values="18;34;8;24;18" dur="1.4s" repeatCount="indefinite"/>
    <animate attributeName="y" values="50;34;60;44;50" dur="1.4s" repeatCount="indefinite"/>
  </rect>
</svg>

<!-- ─── Typewriter ─── -->
<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.demolab.com?font=Space+Grotesk&weight=700&size=20&duration=2800&pause=900&color=A78BFA&center=true&vCenter=true&width=650&height=50&lines=%F0%9F%8E%A4+%22Hey+Luthando%2C+remind+me+to+study%22;%F0%9F%A7%A0+Your+assistant+understands+%E2%80%94+and+talks+back;%F0%9F%94%94+It+learns+your+habits+and+checks+in+first;%E2%9C%A8+Built+with+passion+by+Luthando+Candlovu" alt="Typing SVG"/>
</a>

<br/><br/>

<!-- ─── Badges ─── -->
<p>
  <a href="#"><img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white&labelColor=1a1a2e"/></a>
  <a href="#"><img src="https://img.shields.io/badge/FastAPI-0.100+-009688?style=for-the-badge&logo=fastapi&logoColor=white&labelColor=1a1a2e"/></a>
  <a href="#"><img src="https://img.shields.io/badge/spaCy-NLP-09A3D5?style=for-the-badge&logoColor=white&labelColor=1a1a2e"/></a>
  <a href="#"><img src="https://img.shields.io/badge/React%20Native-0.76-61DAFB?style=for-the-badge&logo=react&logoColor=black&labelColor=1a1a2e"/></a>
  <a href="#"><img src="https://img.shields.io/badge/Web%20Speech%20API-Voice-FF6B35?style=for-the-badge&logo=googlechrome&logoColor=white&labelColor=1a1a2e"/></a>
</p>
<p>
  <img src="https://img.shields.io/badge/License-MIT-F59E0B?style=for-the-badge&labelColor=1a1a2e"/>
  <img src="https://img.shields.io/badge/PRs-Welcome%20%F0%9F%91%8B-10B981?style=for-the-badge&logo=github&labelColor=1a1a2e"/>
  <img src="https://img.shields.io/badge/Status-Active%20%F0%9F%9F%A2-success?style=for-the-badge&labelColor=1a1a2e"/>
  <img src="https://img.shields.io/github/stars/LuthandoCandlovu/Smart_Assistance?style=for-the-badge&color=FFD700&logo=github&labelColor=1a1a2e&label=Stars%20%E2%AD%90"/>
</p>

</div>

---

<br/>

## 🖥️ App Preview

<div align="center">

<img src="https://github.com/user-attachments/assets/e6f41ef1-d479-4b54-a9d9-e65074142990" width="800" alt="Hey Luthando — Smart Assistant Interface"/>

<br/>

> *The Smart Assistant UI — clean, conversational, and voice-ready*

</div>

<br/>

---

## 🌟 What is Hey Luthando?

<div align="center">

```
╔══════════════════════════════════════════════════════════════════════╗
║                                                                      ║
║   A context-aware, voice-activated AI assistant that doesn't         ║
║   just answer — it  A N T I C I P A T E S.                          ║
║                                                                      ║
║   Say  "Hey Luthando"  and watch it adapt to your time of day,       ║
║   your habits, and your life. It talks back, learns your routine,    ║
║   and proactively nudges you — before you even ask.                  ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

</div>

---

##  Feature Showcase

<div align="center">

| &nbsp;Feature&nbsp; | Description | Status |
|:---:|:---|:---:|
| 🎤 **Wake Word** | Hands-free activation — just say *"Hey Luthando"* | ![](https://img.shields.io/badge/-LIVE-10B981?style=flat-square) |
| 🧠 **NLP Engine** | Intent recognition + entity extraction powered by spaCy | ![](https://img.shields.io/badge/-LIVE-10B981?style=flat-square) |
| 🔔 **Proactive Mode** | *"You usually study now — want to start?"* | ![](https://img.shields.io/badge/-LIVE-10B981?style=flat-square) |
| 💬 **Conversational UI** | Full chat history with beautiful voice output | ![](https://img.shields.io/badge/-LIVE-10B981?style=flat-square) |
| 🌍 **Real-time Weather** | Live weather via external API integration | ![](https://img.shields.io/badge/-LIVE-10B981?style=flat-square) |
| 📱 **PWA / Mobile** | Works as a Progressive Web App on any device | ![](https://img.shields.io/badge/-LIVE-10B981?style=flat-square) |
| 🔐 **Voice Auth** | Speaker identification & voice authentication | ![](https://img.shields.io/badge/-COMING%20SOON-F59E0B?style=flat-square) |
| 🏠 **Smart Home** | Control mock smart home devices by voice | ![](https://img.shields.io/badge/-COMING%20SOON-F59E0B?style=flat-square) |
| 🔇 **Offline Mode** | Full offline via Whisper.cpp / Vosk | ![](https://img.shields.io/badge/-PLANNED-6366F1?style=flat-square) |

</div>

---

## 🎬 Live Demo

<div align="center">

<img src="https://media.giphy.com/media/3oKIPnAiaMCws8nOsE/giphy.gif" width="520" alt="Voice Demo GIF"/>

<br/><br/>

**💬 Try saying these after *"Hey Luthando"*:**

```
🗣️  "Remind me to study tonight"      →   📌 Sets a contextual reminder
🗣️  "What's the weather like?"        →   🌦️  Fetches live weather data
🗣️  "How are you?"                    →   😄 Casual, personality-driven reply
🗣️  "What should I do right now?"     →   💡 Habit-based proactive suggestion
🗣️  "Set a timer for 25 minutes"      →   ⏱️  Pomodoro-style focus timer
```

</div>

---

## 🏗️ System Architecture

```mermaid
flowchart TB
    User(["👤 User"])

    subgraph CLIENT["  🌐  CLIENT LAYER  "]
        direction LR
        Wake["⚡ Wake Word\nannyang.js"]
        STT["🎙️ Speech-to-Text\nWeb Speech API"]
        UI["🖥️ Chat UI\nHTML / CSS / JS"]
        TTS["🔊 Text-to-Speech\nWeb Speech API"]
    end

    subgraph BACKEND["  🐍  BACKEND LAYER — FastAPI  "]
        direction TB
        Router["🔌 API Router\nPOST /api/chat"]
        NLP["🧠 NLP Engine\nspaCy · Intent + Entity"]
        CTX["⚙️ Context Engine\nTime · Habits · Rules"]
        PRO["💡 Proactive Service\nPolling every 30 s"]
    end

    subgraph STORAGE["  💾  DATA LAYER  "]
        H["📁 habits.json"]
        T["⏱️ timestamps.json"]
    end

    subgraph EXTERNAL["  🌍  EXTERNAL  "]
        W["🌦️ Weather API"]
    end

    User -->|"Hey Luthando…"| Wake
    Wake --> STT
    STT -->|transcribed text| UI
    UI -->|POST request| Router
    Router --> NLP
    NLP --> CTX
    CTX <--> H
    CTX --> PRO
    PRO <--> T
    Router -->|weather intent| W
    Router -->|JSON reply| UI
    UI --> TTS
    TTS -->|voice| User

    style CLIENT   fill:#1a0533,stroke:#7C3AED,color:#E9D5FF
    style BACKEND  fill:#0d1b4b,stroke:#3B82F6,color:#BFDBFE
    style STORAGE  fill:#0f3460,stroke:#F59E0B,color:#FEF3C7
    style EXTERNAL fill:#0a2e1a,stroke:#10B981,color:#D1FAE5
```

---

## 🔄 Voice Request Lifecycle

```mermaid
sequenceDiagram
    actor User as 👤 User
    participant Wake as ⚡ Wake Word
    participant STT  as 🎙️ Speech-to-Text
    participant API  as 🐍 FastAPI
    participant NLP  as 🧠 spaCy NLP
    participant CTX  as ⚙️ Context Engine
    participant TTS  as 🔊 Text-to-Speech

    Note over User,TTS: Full round-trip  < 400 ms  on local network

    User ->> Wake: "Hey Luthando, remind me to study"
    Wake ->> STT: Activate listening
    STT  ->> API: POST /api/chat { text }
    API  ->> NLP: parse(text)
    NLP -->> API: { intent: "reminder", entity: "study" }
    API  ->> CTX: check_context(intent, entity)
    CTX -->> API: { match: true, habit_score: 0.87 }
    API -->> STT: { response: "Reminder set! You usually study now 📚" }
    STT  ->> TTS: speak(response)
    TTS  ->> User: 🔊 Voice reply
```

---

## 🚀 Getting Started

<details open>
<summary><b>📋 Prerequisites</b></summary>
<br/>

```
✅  Python 3.9+
✅  Chrome or Edge  (Firefox has partial Web Speech API support)
✅  Node 18+        (optional — only needed for React Native)
✅  Microphone access granted in browser
```

</details>

<br/>

### `Step 1` &nbsp;—&nbsp; Clone

```bash
git clone https://github.com/LuthandoCandlovu/Smart_Assistance.git
cd Smart_Assistance
```

### `Step 2` &nbsp;—&nbsp; Backend

```bash
cd backend

# 🐍 Set up virtual environment
python -m venv venv
source venv/bin/activate          # Linux / macOS
# .\venv\Scripts\Activate.ps1    # Windows PowerShell

# 📦 Install dependencies
pip install -r requirements.txt
python -m spacy download en_core_web_sm

# 🚀 Start the server
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | `GET` | Health check |
| `/api/chat` | `POST` | Main conversation endpoint |
| `/api/suggest` | `GET` | Proactive suggestion poll |
| `/docs` | `GET` | Auto-generated Swagger UI |

### `Step 3` &nbsp;—&nbsp; Frontend

```bash
# Zero build step — just open:
open frontend.html        # macOS
start frontend.html       # Windows
xdg-open frontend.html    # Linux
```

> 💡 **Tip:** Need HTTPS for microphone on stricter browsers?  
> Run `python -m http.server 8080` and open `http://localhost:8080/frontend.html`

---

## 🧠 Tech Stack

<div align="center">

```
 ┌─────────────────────────────────────────────────────────────────────┐
 │                🤖  H E Y   L U T H A N D O   S T A C K             │
 ├──────────────────┬──────────────────────┬───────────────────────────┤
 │  🎤 VOICE LAYER  │  🐍 BACKEND           │  💾 DATA / INFRA          │
 │                  │                      │                           │
 │  annyang.js      │  FastAPI (Python)    │  habits.json              │
 │  Web Speech API  │  spaCy (NLP)         │  timestamps.json          │
 │  TTS Synthesis   │  Context Engine      │  JSON flat-file store     │
 │  Wake Word Rec.  │  Proactive Poller    │                           │
 ├──────────────────┴──────────────────────┴───────────────────────────┤
 │                      🌍 EXTERNAL SERVICES                            │
 │           OpenWeather API  ·  Smart Home Mock API (coming soon)     │
 └─────────────────────────────────────────────────────────────────────┘
```

</div>

| Layer | Technology | Why chosen |
|:---:|:---|:---|
| 🎤 Wake Word | `annyang.js` | Browser-native, zero latency, no server round-trip |
| 🗣️ Speech-to-Text | Web Speech API | On-device, free, Chrome/Edge optimised |
| 🧠 NLP | `spaCy` | Fast, accurate, excellent entity recognition |
| ⚡ API | `FastAPI` | Async Python, blazing fast, auto Swagger docs |
| 🔊 TTS | Web Speech API | Multi-voice, no API key, works offline |
| 💾 Storage | JSON files | Zero-dependency, portable, human-readable |

---

## 📁 Project Structure

```
Smart_Assistance/
│
├── 📂 backend/
│   ├── 🐍 app.py                  ← FastAPI application entry point
│   ├── 🧠 nlp_engine.py           ← spaCy intent + entity parser
│   ├── ⚙️  context_engine.py       ← Time, habit & contextual rules
│   ├── 💡 proactive.py            ← Proactive suggestion polling service
│   ├── 📂 data/
│   │   ├── 📄 habits.json         ← Learnt user habits store
│   │   └── ⏱️  timestamps.json     ← Last suggestion timestamps
│   └── 📋 requirements.txt
│
├── 🌐 frontend.html               ← Single-file UI  (HTML + CSS + JS)
├── 📸 screenshots/
│   └── 🖼️  app-preview.png
├── 🎬 demo.gif
└── 📖 README.md
```

---

## 🔮 Roadmap

```mermaid
gantt
    title  Hey Luthando — Development Roadmap
    dateFormat  YYYY-MM
    section Shipped
    Wake word and STT            :done,   2024-01, 2024-02
    NLP intent recognition       :done,   2024-02, 2024-03
    Context-aware suggestions    :done,   2024-03, 2024-04
    Proactive habit polling      :done,   2024-04, 2024-05
    PWA mobile support           :done,   2024-05, 2024-06
    section 🔧 In Progress
    Voice authentication         :active, 2024-06, 2024-08
    Push notifications           :active, 2024-07, 2024-09
    section 🌟 Planned
    Full offline mode (Whisper)  :        2024-09, 2024-11
    Smart home integration       :        2024-10, 2025-01
    React Native mobile app      :        2024-11, 2025-02
    Multi-language support       :        2025-01, 2025-04
```

---

## 🤝 Contributing

<div align="center">

**Every PR, issue, and idea makes this better. Jump in! 🚀**

</div>

```bash
# 1️⃣  Fork on GitHub, then clone your fork
git clone https://github.com/<your-username>/Smart_Assistance.git

# 2️⃣  Create your feature branch
git checkout -b feature/my-cool-feature

# 3️⃣  Commit with a clear message
git commit -m "✨ Add my cool feature"

# 4️⃣  Push and open a Pull Request
git push origin feature/my-cool-feature
```

<details>
<summary>📋Contribution Guidelines</summary>
<br/>

- Follow **PEP 8** for all Python code
- Keep components small and single-purpose
- Write clear, descriptive commit messages
- Test in **Chrome** and **Edge** before submitting
- Update the README if you add a new feature or endpoint

</details>

---

## 📊 GitHub Stats

<div align="center">

<img height="170" src="https://github-readme-stats.vercel.app/api?username=LuthandoCandlovu&show_icons=true&theme=tokyonight&hide_border=true&bg_color=0d0221&title_color=A78BFA&icon_color=7C3AED&text_color=C4B5FD&border_radius=12"/>
&nbsp;
<img height="170" src="https://github-readme-stats.vercel.app/api/top-langs/?username=LuthandoCandlovu&layout=compact&theme=tokyonight&hide_border=true&bg_color=0d0221&title_color=A78BFA&text_color=C4B5FD&border_radius=12"/>

<br/><br/>

<img src="https://github-readme-activity-graph.vercel.app/graph?username=LuthandoCandlovu&bg_color=0d0221&color=A78BFA&line=7C3AED&point=C4B5FD&area=true&hide_border=true" width="95%" alt="Contribution Graph"/>

</div>

---

## 📄 License

```
MIT License — © 2024 Luthando Candlovu

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software... you know the rest   Go build something amazing!
```

---

<!-- ═══════════════════════  FOOTER  ═══════════════════════ -->
<div align="center">

<img src="https://capsule-render.vercel.app/api?type=shark&color=0:000d1f,50:0d1b4b,100:1a0533&height=100&section=footer&reversal=true&animation=twinkling" width="100%"/>

<br/>

<!-- Animated snake contribution grid -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/platane/snk/output/github-contribution-grid-snake-dark.svg"/>
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/platane/snk/output/github-contribution-grid-snake.svg"/>
  <img alt="GitHub Contribution Snake" src="https://raw.githubusercontent.com/platane/snk/output/github-contribution-grid-snake-dark.svg" width="88%"/>
</picture>

<br/><br/>

**Made with** &nbsp;🎤&nbsp; **voice,** &nbsp;🧠&nbsp; **intelligence, and** &nbsp;❤️&nbsp; **by**

[![GitHub](https://img.shields.io/badge/Luthando%20Candlovu-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/LuthandoCandlovu)

<br/>

*If Hey Luthando impressed you, drop a ⭐ — it means the world!*

<img src="https://komarev.com/ghpvc/?username=LuthandoCandlovu&label=Profile+Views&color=7C3AED&style=flat-square" alt="Profile Views"/>

</div>
