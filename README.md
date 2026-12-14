# AI Marketing Performance Intelligence Engine (Meta Ads + GoHighLevel)

Proactive multi-client diagnostic engine built for digital marketing agencies — goes beyond passive reporting dashboards by **detecting funnel deterioration, diagnosing root causes, generating creative alternatives, and tracking corrective action implementation**.

## Included Capabilities (Verified with `pytest`)
- **Full-Funnel Anomaly Detection (`marketing_intel.py`):** Evaluates CTR, Landing Page CVR, GoHighLevel Lead-to-Appointment Booking Rate, CPA, and ROAS against per-client baselines.
- **Root-Cause Classification:** Isolates `CREATIVE_FATIGUE`, `LANDING_PAGE_LEAK`, `GHL_NURTURE_LEAK`, and `CPA_SPIKE` with concrete quantified evidence.
- **Creative Alternatives & Action Tracker:** Generates fresh ad hook alternatives and logs every recommended fix in SQLite (`action_tracker`) to verify implementation and lift.
- **FastAPI REST API:** Ready to wire directly to Meta Marketing API webhooks, GoHighLevel API v2, and Slack/Email alerts.

## Run Tests
```bash
pip install fastapi httpx pytest
pytest test_marketing_intel.py -v
```
---

## Commercial Starter Kit & Fast Custom Deployment (24h Turnaround)

- **All-in-One Commercial Bundle ($25 USD, Agency License, 5/5 `pytest` PASSED):**  
  Get all 4 production Python engines (`OpenAI <-> MCP Bridge`, `29-Op Gmail Automation MCP`, `AI Marketing Intelligence`, `BPO Document Agent`) with `.env.example`, unified test runner, and commercial usage rights:  
  https://huyclone.gumroad.com/l/sixskt
- **Need custom integration, OAuth 2.0 setup, or a $25–$75 quick-fix delivered in 24h?**  
  - Freelancer: https://www.freelancer.com/u/hykalzik  
  - Direct Contact / PayPal Business: `huyfa0952@gmail.com`  
  - EVM Receive-Only (Base / Polygon / Arbitrum / ETH): `0x8C2c97795aaBbf63839d5C155b2C754db46D2ff6`
