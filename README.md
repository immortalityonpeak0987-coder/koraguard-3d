<div align="center">

<h1>KoraGuard 3D — Global Winter Fog-Wall &amp; Black-Ice Radar</h1>
<p><em>Hands-Free Winter Highway Safety Copilot powered by AWS Strands Agents &amp; 3D Globe Telemetry</em></p>

<p>
  <a href="https://strandsagents.com/"><img src="https://img.shields.io/badge/AWS-Strands%20Agents%20SDK-FF9900?style=for-the-badge&logo=amazonaws&logoColor=white" alt="AWS Strands Agents" /></a>
  <a href="https://maplibre.org/"><img src="https://img.shields.io/badge/3D%20Globe-MapLibre%20GL%20v5-38BDF8?style=for-the-badge&logo=mapbox&logoColor=white" alt="MapLibre 3D Globe" /></a>
  <a href="https://fastapi.tiangolo.com/"><img src="https://img.shields.io/badge/Backend-FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" /></a>
  <a href="https://open-meteo.com/"><img src="https://img.shields.io/badge/Weather-Open--Meteo%20Live-2563EB?style=for-the-badge" alt="Open-Meteo" /></a>
  <a href="https://www.wemakedevs.org/aws/winter"><img src="https://img.shields.io/badge/WeMakeDevs-AWS%20Winter%20Hacks%202026-A855F7?style=for-the-badge" alt="WeMakeDevs Winter Hacks" /></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge" alt="MIT License" /></a>
</p>

<img src="./assets/globe-view.png" alt="KoraGuard 3D Global Fog Radar" width="100%" />

</div>

---

## The Winter Problem

Every winter, sudden **20-meter zero-visibility fog walls** and **black-ice patches** on major expressways (Yamuna Expressway, NH-44, Himalayan hill roads, and winter motorways worldwide) trigger deadly multi-vehicle pileups.

- **Standard map apps react too late** — they turn red only *after* a crash creates traffic.
- **Static weather apps miss hyperlocal pockets** — fog walls shift every 15–20 minutes.
- **Drivers cannot type while driving** in near-zero visibility.

---

## What KoraGuard 3D Does

| Feature | How It Helps Drivers in Winter |
| :--- | :--- |
| **Google-Earth 3D Globe to Street Zoom** | Start at a 3D Earth view and smoothly fly down to tilted highway/street level anywhere worldwide. |
| **Hands-Free Voice Reporting** | Tap once, speak any city or highway hazard (Web Speech API), and hear spoken safe-speed guidance. |
| **AWS Strands Autonomous Agent** | Parses natural voice reports, geocodes locations, checks live dew-point & visibility, and logs hazards automatically. |
| **20-Minute Auto-Expiring TTL** | Fog moves fast — every hazard shows a live ticking TTL countdown and auto-expires after 20 minutes. |
| **10 km Multi-Driver Corroboration** | Uses Haversine distance matching so 2+ nearby reports automatically upgrade `UNVERIFIED` to `CONFIRMED`. |

---

## Visual Preview

| 3D Earth Globe & Global HUD | Street-Level Fog Zoom & Advisory |
| :---: | :---: |
| <img src="./assets/globe-view.png" alt="3D Globe View" width="420" /> | <img src="./assets/street-zoom.png" alt="Street Level Zoom" width="420" /> |

---

## Where AWS Fits (AWS Strands Agents SDK)

KoraGuard is built on the official open-source **AWS Strands Agents SDK** (`strands-agents`) as its autonomous reasoning and tool-calling engine (`backend/main.py`). The **AWS Strands Agent** orchestrates **3 custom `@tool` functions**:

1. **`geocode_location(place_name)`** — Resolves spoken highway/city names worldwide via OpenStreetMap Nominatim.
2. **`get_live_weather(lat, lng)`** — Pulls live visibility, temperature, humidity, and dew-point spread from Open-Meteo (`CLEAR` / `MODERATE` / `SEVERE`).
3. **`log_fog_report(location_name, lat, lng, severity, note)`** — Stores the hazard with a 20-minute TTL and 10 km radius corroboration check.

### System Architecture

```mermaid
flowchart LR
    U["Driver Voice / Click on 3D Globe"] --> FE["MapLibre 3D + Glass HUD"]
    FE -->|POST /report| API["FastAPI Server"]
    API --> SA["AWS Strands Agent SDK"]
    SA -->|Tool 1| T1["geocode_location"]
    SA -->|Tool 2| T2["get_live_weather"]
    SA -->|Tool 3| T3["log_fog_report + 20m TTL"]
    T3 --> DB[("Active Hazard Store + 10km Haversine")]
    DB -->|Safe Speed + Spoken Alert| FE
```

### Live Agent Execution Flow

```mermaid
sequenceDiagram
    actor Driver
    participant UI as KoraGuard 3D UI
    participant Strands as AWS Strands Agent
    participant Tools as Geo + Weather + TTL Store

    Driver->>UI: Speaks "Zero visibility fog in Mathura"
    UI->>Strands: POST /report (transcript)
    Strands->>Tools: geocode_location("Mathura, India")
    Strands->>Tools: get_live_weather(lat, lng)
    Strands->>Tools: log_fog_report(severity, 20m TTL)
    Tools-->>Strands: CONFIRMED / UNVERIFIED + Fog Risk
    Strands-->>UI: Spoken Safe Speed (30 km/h) + Coordinates
    UI->>Driver: 3D Fly-To Street Zoom + Voice Alert
```

---

## System Requirements & Prerequisites

| Requirement | Details |
| :--- | :--- |
| **Operating System** | Windows 10/11 (`start.bat`), macOS or Linux (`start.sh`) |
| **Python** | Python **3.10 or higher** with `pip` installed ([Download Python](https://www.python.org/downloads/)) |
| **Browser** | **Google Chrome** or **Microsoft Edge** (WebGL enabled for 3D Globe + Web Speech API for voice) |
| **API Key (Free)** | Free **Gemini API Key** from [Google AI Studio](https://aistudio.google.com/apikey) (no credit card or AWS account required) |
| **Internet & Mic** | Active internet for Open-Meteo weather & OpenFreeMap 3D tiles; mic optional (text & presets also work) |

---

## Quickstart — How to Activate & Run

### Option 1: 1-Click Auto-Launch on Windows (`start.bat`)

1. **Clone the repository:**
   ```powershell
   git clone [https://github.com/immortalityonpeak0987-coder/koraguard-3d.git](https://github.com/immortalityonpeak0987-coder/koraguard-3d.git)
   cd koraguard-3d
   ```
2. **Double-click `start.bat`** (or run `.\start.bat` in PowerShell).
3. On the first run, paste your free **Google AI Studio `GEMINI_API_KEY`** when prompted (saved locally in `.env`, which is git-ignored).
4. `start.bat` automatically installs dependencies, launches the **AWS Strands Backend** (`:8000`), starts the **3D Globe Frontend** (`:3000`), and opens **`http://127.0.0.1:3000`** in your browser.

### Option 2: 1-Click Auto-Launch on macOS / Linux (`start.sh`)

```bash
git clone [https://github.com/immortalityonpeak0987-coder/koraguard-3d.git](https://github.com/immortalityonpeak0987-coder/koraguard-3d.git)
cd koraguard-3d
chmod +x start.sh
./start.sh
```

### Option 3: Manual Setup (Any OS)

<details>
<summary><b>Click to expand Manual Setup Commands</b></summary>

**Terminal 1 — Start AWS Strands Agent Backend:**
```bash
cd backend
pip install -r requirements.txt

# Windows PowerShell:
$env:GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
# macOS / Linux:
export GEMINI_API_KEY="YOUR_GEMINI_API_KEY"

uvicorn main:app --reload --port 8000
```

**Terminal 2 — Start 3D Globe Frontend:**
```bash
cd frontend
python -m http.server 3000
```
Open **`http://127.0.0.1:3000`** in Chrome or Edge.
</details>

<details>
<summary><b>Project Structure &amp; API Endpoints</b></summary>

```text
koraguard-3d/
├── start.bat                # 1-click Windows launcher
├── start.sh                 # 1-click macOS / Linux launcher
├── LICENSE                  # MIT License
├── assets/
│   ├── globe-view.png       # 3D Earth overview screenshot
│   └── street-zoom.png      # Street-level zoom & alert screenshot
├── backend/
│   ├── main.py              # AWS Strands Agent + 3 @tools + FastAPI
│   └── requirements.txt     # Python dependencies
├── frontend/
│   └── index.html           # MapLibre 3D Globe + Glass HUD + Web Speech API
└── README.md
```

- `GET /status?lat={lat}&lng={lng}` — Live Open-Meteo fog telemetry, safe speed, and active non-expired TTL hazards.
- `POST /report` — Accepts `{ "transcript": "..." }`, runs the **AWS Strands Agent**, and returns the spoken safety alert + updated radar state.
</details>

### Quick Troubleshooting
- **Voice button not responding?** Use **Chrome or Edge** and allow microphone permission, or use the text box / one-click presets.
- **`Backend not reachable` banner?** Check that the Backend window (`uvicorn` on port `8000`) is running without errors.
- **Want to change API key?** Delete `.env` locally and run `start.bat` (or `./start.sh`) again.

---

## Open-Source Credits & Licenses

All third-party libraries and public APIs used in KoraGuard 3D are open-source or free-tier permissive services:

- **AWS Strands Agents SDK** — Apache-2.0 License (`strands-agents`)
- **MapLibre GL JS v5** — BSD-3-Clause License
- **FastAPI & Uvicorn** — MIT / BSD-3-Clause Licenses
- **OpenFreeMap & OpenStreetMap Nominatim** — OpenStreetMap Data (ODbL)
- **Open-Meteo Weather API** — CC-BY-4.0 (Non-commercial / Open Data)

---

## AI Tools Disclosure

Per **WeMakeDevs × AWS Winter Hacks** rules:
- **AWS Strands Agents SDK** (`strands-agents[gemini]`) — Runtime AI agent orchestration and tool calling (powered by Gemini 2.5 Flash).
- **Gemini** — Used during the hackathon for architecture planning, code generation, debugging, and documentation.

---

## License

This project is licensed under the **MIT License** — see the [LICENSE](./LICENSE) file for details.

<div align="center">
Built for <b>WeMakeDevs × AWS Winter Hacks 2026 by Team Northwind Builders</b>
</div>
