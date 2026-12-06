# EveryMatch · Multi-Agent Task Console

[![Verify Release Assets](https://github.com/puhuiai/everymatch/actions/workflows/verify-release-assets.yml/badge.svg)](https://github.com/puhuiai/everymatch/actions/workflows/verify-release-assets.yml)
![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11-0078D4)
![Price](https://img.shields.io/badge/price-free-2ea043)

![EveryMatch UI](assets/ui-home.png)

<sub>EveryMatch 1.5.0 running locally: 9 agents, 8 ready. Default path is plan first, then execute after you confirm cost and output folder.</sub>

[简体中文](README.md) | **English**

A free Windows desktop console that turns one sentence into a multi-agent task plan.
It breaks the work into steps, matches each step to an agent that can actually do it,
runs them, and then has a **separate** agent verify the output before calling it done.

No cloud account of ours is involved. It runs on your machine, with your models.

---

## Download

**Windows installer (recommended)** — [everymatch-1.5.0-windows](https://github.com/puhuiai/everymatch/releases/tag/everymatch-1.5.0-windows)

- Fast mirror (Shanghai): <https://puhuiai.com.cn/static/EveryMatch_Setup_v1.5.0.exe>

- Installer: [`EveryMatch_Setup_v1.5.0.exe`](https://github.com/puhuiai/everymatch/releases/download/everymatch-1.5.0-windows/EveryMatch_Setup_v1.5.0.exe) (25,728,091 bytes)
- SHA-256: `c23f19b2e589248cc2352935f26c04e0ff9dfe0ae841a0b8694ef0785330be93`
- Verify on Windows:

```powershell
Get-FileHash .\EveryMatch_Setup_v1.5.0.exe -Algorithm SHA256
```

> **Two things to know before installing**
>
> 1. The installer is **not code-signed**. Windows SmartScreen will say "unknown publisher".
>    Click **More info → Run anyway**. The checksum above is how you confirm the file is intact.
> 2. **No admin rights and no `D:` drive required.** It installs per-user into
>    `%LOCALAPPDATA%\\Programs\\EveryMatch`. Data goes to `D:\\EveryMatch\\data` when a `D:` drive
>    exists (existing installs keep their data), otherwise to `%LOCALAPPDATA%\\EveryMatchData`.

---

## What it does

| | |
|---|---|
| **One sentence → a plan** | Describe the goal in plain language. It drafts the steps, the agent for each step, the model, and the output file — **before** running anything. |
| **Confirm before spend** | The default path is *generate plan → review cost and output folder → execute*. Nothing runs until you say so. |
| **Capability-based dispatch** | 466 model records, 383 skill records, 6 built-in agents. Each step is matched by capability tags and measured performance, not by a fixed pipeline. |
| **Five optimization targets** | Balanced / lowest cost / fastest / best quality / privacy-first. |
| **Real execution, honest failures** | It calls local agents for real. If a step fails, it reports failure — it does not fake success. |
| **Independent verification** | High-risk steps are judged by a *different* agent that reads the actual output and its hash. Empty placeholder files do not pass. |
| **Stop on failure, resume later** | A failed step does not keep burning money. Re-running reuses steps already completed. |
| **Full local audit trail** | Conversations, plans, steps, models, artifacts, errors and costs are written to a local database. |

## How it works

```text
your one sentence
   ↓
EveryMatch: match agents + models by capability → execute under control → artifacts on disk
   ↓
independent verification: read the acceptance criteria + artifact content and hash → pass / reject
```

Supported local execution adapters: **Hermes, Codex, Claude Code, OpenClaw, local Ollama**,
plus a manual "handoff" mode that only writes a `HANDOFF.md` and executes nothing.

## Install

1. Windows 10 or 11 (x64). No `D:` drive needed.
2. Run `EveryMatch_Setup_v1.5.0.exe`. It installs to `%LOCALAPPDATA%\\Programs\\EveryMatch` — no UAC prompt.
3. When SmartScreen warns: **More info → Run anyway**.
4. Launch "EveryMatch" from the Start menu or desktop.
5. Describe the task, click **Generate plan**, review the steps and the estimated cost, then execute.

Uninstalling removes only the program directory. Your task data is left untouched.

### Portable (Python) editions

If you have no `D:` drive, or you want to run from source with Python 3.10+:

```powershell
python -m pip install -r requirements.txt
.\start.ps1          # or double-click start.cmd
# then open http://127.0.0.1:8090/orchestrator
```

Two portable packages are still published on the 1.4.3 release page:
`EveryMatch_1.4.3_standalone.zip` (console only) and
`EveryMatch_1.4.3_puhui_ai_v3.0_merged.zip` (adds a task-package completion layer).
Both default to port 8090 — do not start them at the same time, or set `EVERYMATCH_PORT` on one.

## Where your data lives

**Installer:** program in `D:\EveryMatch\app`, data in `D:\EveryMatch\data`.
**Portable:** everything inside the extracted folder — `data\` (database, attachments) and `missions\` (per-task workspace and artifacts). Delete the folder to clean up; nothing is written to the registry.

## FAQ

**"Windows protected your PC" / unknown publisher.**
The installer is unsigned. Verify the SHA-256 above, then choose **Run anyway**.

**No `D:` drive.**
Fine — 1.5.0 installs per-user and keeps data in `%LOCALAPPDATA%\EveryMatchData` when no `D:` drive exists.

**Does it start spending money the moment I open it?**
No. The default flow generates a plan first, and you confirm cost and output folder before anything executes.
The software itself is free; model usage is billed to your own provider account.

**A sidebar agent shows as unavailable.**
`online` means the process is alive and authenticated. `installed` only means the CLI exists — run that agent once in a terminal to confirm its login works.

**A task sits spinning.**
Check which agent the status bar is stuck on. The two common causes are a pending login/authorization for that agent, or a local model context that is too large (it retries once at 16K).

**Verification keeps failing.**
The result panel names the reason: missing artifact, placeholder content, hash mismatch, or an acceptance clause that was not covered. Adjust the task or switch models and re-run that step — completed steps are reused.

**Can several people share one instance?**
No. This version is single-user, local. Multi-user needs authentication, quotas, audit and key custody that are explicitly out of scope for this build.

**Does it upload my files?**
No. Apart from calls made by the agents *you* configured, the program does not send data out, and it does not expose itself to other machines on the LAN by default.

**Is it open source?**
No. It is free to use, but distributed as a runnable package only. The exact permissions are in [LICENSE](LICENSE).

## Feedback

Open an issue using the repository template and include the app version, your Windows version, and reproduction steps.
For security issues, do **not** open a public issue — use GitHub private vulnerability reporting as described in [SECURITY.md](SECURITY.md).

---

Built and maintained by Wang Jun · PuhuiAI · <https://puhuiai.com.cn>
