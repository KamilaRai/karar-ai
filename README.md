# Karar — AI Meeting Intelligence for CIS Markets

> **Karar** (карар) means *"decision"* in Kazakh, Kyrgyz, Uzbek, Azerbaijani, and Arabic — spoken by 500M+ people across Central Asia and the Middle East.

Every meeting should end with a karar. Ours makes sure it does.

---

## The Problem

Companies across the CIS region hold thousands of meetings every week. Decisions get made verbally, tasks are forgotten, follow-ups never happen. Existing tools like Otter.ai and Fireflies ignore this market entirely — no Russian, no Kazakh, no Kyrgyz, no CIS integrations.

**The result:** Billions of dollars in lost productivity, every year.

---

## The Solution

Karar is an AI-powered meeting assistant that:

1. **Transcribes** meetings in 8+ CIS and regional languages (Russian, Kazakh, Kyrgyz, Uzbek, Tajik, Azerbaijani, Armenian, Georgian)
2. **Extracts** decisions, action items, owners, and deadlines automatically
3. **Generates** a formal meeting protocol in the correct local format
4. **Sends** follow-up emails to all participants with one click
5. **Integrates** with 1C, Bitrix24, Jira, and Notion

---

## Why Now

- Post-2022 shift away from Western SaaS created a gap in the CIS enterprise market
- LLM costs dropped 10x in 2023–2024, making per-meeting AI economically viable
- Whisper (OpenAI) now supports all CIS languages with high accuracy
- No competitor has localized for this market

---

## Market

| Segment | Size |
|---|---|
| CIS Countries (primary) | 280M people, $2.1T GDP |
| Central Asia + Caucasus | 80M people, fastest growing region |
| Total Addressable Market | $4.2B (meeting productivity software) |
| Serviceable Market (CIS) | $380M |

---

## Business Model

**B2B SaaS — per-seat subscription**

| Plan | Price | Target |
|---|---|---|
| Starter | $8/seat/month | SMB, 5–50 employees |
| Business | $19/seat/month | Mid-market, 50–500 employees |
| Enterprise | from $200/company | 500+ employees, custom integrations |

Additional revenue: API access for enterprises building on top of Karar.

---

## Tech Stack

```
Audio/Video Input
      ↓
OpenAI Whisper API  ←  Language auto-detection
      ↓
Transcript (any CIS language)
      ↓
Claude API  ←  Structured extraction (decisions, tasks, owners)
      ↓
Karar Backend (FastAPI / Python)
      ↓
┌─────────────────────────────────┐
│  Web App  │  API  │  Integrations│
│ (React)   │       │ 1C·Bitrix·Jira│
└─────────────────────────────────┘
```

---

## Traction & Roadmap

**MVP (current):**
- Web interface with transcript input and audio upload
- 8-language support
- Decision/task extraction
- Follow-up email generation

**Q2 2026:**
- Live meeting bot (joins Zoom/Teams/Google Meet)
- Bitrix24 and 1C integration
- Mobile app (iOS/Android)

**Q3 2026:**
- Organizational analytics ("this task has been assigned 3 times and never completed")
- Multi-language meetings (Kazakh + Russian in one meeting)
- Enterprise compliance protocol format (legally valid in KZ, KG, UZ)

**Q4 2026:**
- Expand to Middle East (Arabic)
- Series A fundraise

---

## Team

*[Your name]* — Founder & CEO
Background in [your industry], experienced the problem firsthand as a manager at [company]. Deep understanding of CIS enterprise procurement and operations.

---

## Why Us

- **Insider knowledge:** We've lived this problem in CIS enterprise environments
- **Regional focus:** We're not adapting a Western product — we're building for this market first
- **Distribution advantage:** Direct access to mid-market companies in KG, KZ, UZ through existing networks
- **Data moat:** As we grow, our meeting corpus becomes a proprietary dataset for CIS business language models

---

## Contact

**Email:** hello@karar.ai
**Demo:** [karar.ai](https://karar.ai)
**GitHub:** github.com/karar-ai

---

*Built for the Dive into Silicon Valley program — High Technology Park, Kyrgyz Republic*
