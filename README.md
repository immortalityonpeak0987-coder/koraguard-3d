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
| **AWS Strands Autonomous Agent** | Parses natural voice reports, geocodes locations, checks live dew-point &amp; visibility, and logs hazards automatically. |
| **20-Minute Auto-Expiring TTL** | Fog moves fast — every hazard shows a live ticking TTL countdown and auto-expires after 20 minutes. |
| **10 km Multi-Driver Corroboration** | Uses Haversine distance matching so 2+ nearby reports automatically upgrade `UNVERIFIED` to `CONFIRMED`. |

---

## Visual Preview

| 3D Earth Globe &amp; Global HUD | Street-Level Fog Zoom &amp; Advisory |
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

---

## System Requirements &amp; Prerequisites

| Requirement | Details |
| :--- | :--- |
| **OS** | Windows 10/11 (`start.bat`), macOS / Linux (`start.sh`) |
| **Python** | Python **3.10+** with `pip` |
| **Browser** | **Google Chrome** or **Microsoft Edge** (WebGL + Web Speech API) |
| **API Key (Free)** | Free **Gemini API Key** from [Google AI Studio](https://aistudio.google.com/apikey) (no AWS account/card needed) |

---

## Quickstart — How to Activate &amp; Run

- **Windows (1-Click):** Clone repo and double-click **`start.bat`** (paste your free `GEMINI_API_KEY` on first run — auto-starts backend, frontend, and opens `http://127.0.0.1:3000`).
- **macOS / Linux (1-Click):** Run `chmod +x start.sh && ./start.sh`.
- **Manual:**
  1. `cd backend && pip install -r requirements.txt` → set `GEMINI_API_KEY` → `uvicorn main:app --reload --port 8000`
  2. `cd frontend && python -m http.server 3000` → open `http://127.0.0.1:3000`.

---

## Open-Source Credits &amp; Licenses

- **AWS Strands Agents SDK** — Apache-2.0 (`strands-agents`)
- **MapLibre GL JS v5** — BSD-3-Clause
- **FastAPI &amp; Uvicorn** — MIT / BSD-3-Clause
- **OpenFreeMap &amp; OpenStreetMap Nominatim** — OpenStreetMap Data (ODbL)
- **Open-Meteo Weather API** — CC-BY-4.0

---

## AI Tools Disclosure

Per **WeMakeDevs × AWS Winter Hacks** rules:
- **AWS Strands Agents SDK** (`strands-agents[gemini]`) — Runtime AI agent orchestration and tool calling (powered by Gemini 2.5 Flash).
- **Gemini** — Used during the hackathon for architecture planning, code scaffolding, debugging, and documentation.

---

## License

Licensed under the **MIT License** — see [LICENSE](./LICENSE).
