# ANVL — Local AI Control Plane (Windows 10/11 • CUDA)

**Private AI on the PC you already own.**

ANVL is a standalone, local-first control plane for `llama-server` on Windows CUDA rigs. One executable. Zero cloud accounts. Runs strictly on `127.0.0.1:8090`.

**[⬇ Download ANVL v1.1 (Win64)](https://github.com/dbentz89/ANVL/releases/download/latest/ANVL-v1.1-win64.zip)**  
Landing page: https://anvl.netlify.app/

## What It Does
- **Hard VRAM Guardrails:** Deterministic `llama-server` defaults (`-ngl 99 -fa on -ctk/-ctv q8_0 -np 1 -fit off`) to prevent silent system-RAM spillover on 12–16 GB cards.
- **Router Mode (`--models-max 1`):** Swap models cleanly via `models.ini` without juggling PowerShell windows.
- **Live Telemetry:** VRAM, Load %, Temp (°C), Power (W), Voltage (V), and live tok/s.
- **BrainBench & Constraint Sandbox:** Run repeatable pass/fail constraint checks across local models.
- **Cloud Spend Avoided Odometer:** Tracks local token usage in `usage_ledger.json` against typical API rates.

## Requirements
- Windows 10 or 11 (64-bit)
- NVIDIA GPU with 8 GB+ VRAM (12–16 GB+ recommended)
- Disk space for GGUF models (1–15 GB each)

## Quick Start
1. Download `ANVL-v1.1-win64.zip` and extract `ANVL.exe`.
2. Double-click `ANVL.exe`.
3. Open `http://127.0.0.1:8090` in your browser.

> **Antivirus Note:** `ANVL.exe` is an unsigned PyInstaller binary, so Norton / Windows Defender SmartScreen may throw a generic reputation warning on first download. It contains zero telemetry and runs strictly offline on localhost.

## Tiers
- **Free ($0 forever):** 1 active model slot, 16 GB VRAM cap, basic telemetry, hard VRAM guardrails.
- **Pro ($49 one-time):** Unlimited router mode, uncapped VRAM + Rig Simulator, full live telemetry, theme switcher, BrainBench suite, unlimited Multi-Agent Relay.

## Contact
Questions or Pro licenses: `run.anvl@gmail.com`  
Built on `llama.cpp` (MIT).
