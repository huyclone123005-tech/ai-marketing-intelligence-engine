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
