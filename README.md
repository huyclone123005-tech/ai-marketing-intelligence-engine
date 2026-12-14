# AI Marketing Performance Intelligence Engine (Meta Ads + GoHighLevel)

FastAPI + SQLite cross-channel performance attribution & proactive funnel deterioration detector for marketing agencies running Meta Ads + GoHighLevel CRM.

## Architecture

```mermaid
flowchart LR
    Meta["Meta Ads Spend/CTR/LPV"] --> Engine["FastAPI /api/diagnose"]
    GHL["GoHighLevel Leads/Bookings/Revenue"] --> Engine
    Engine --> Rules["Deterministic Funnel Diagnosis (CTR / LP CVR / Appt Rate / CPA / ROAS)"]
    Rules --> Creative["Creative Fatigue Alternatives Generator"]
    Rules --> Tracker["SQLite Multi-Client Action Tracker (/api/actions)"]
```

## Key Capabilities (7/7 `pytest` Verified)
- **Zero-Hallucination KPI Math:** Exact CTR, LP CVR, Appointment Rate, CPA, and ROAS computation with divide-by-zero protection.
- **Automated Bottleneck Classification:** Flags `CREATIVE_FATIGUE`, `LANDING_PAGE_LEAK`, `GHL_NURTURE_LEAK`, and `CPA_SPIKE` with concrete corrective actions.
- **Multi-Client Action Ledger:** Persists recommended interventions per client in SQLite WAL (`/api/actions?client_id=...`).

## Quickstart & Verification

```bash
pip install -r requirements.txt
pytest test_marketing_intel.py -v
```

---

## Commercial Starter Kit & Fast Custom Deployment (24h Turnaround)

- **Live Portfolio & Interactive Demo:** https://huyclone123005-tech.github.io/
- **All-in-One Commercial Starter Kit ($25 USD, Agency License, 28/28 `pytest` PASSED):**  
  https://huyclone.gumroad.com/l/sixskt
- **Hire Dinh Huy:** Freelancer https://www.freelancer.com/u/hykalzik | Email/PayPal `huyfa0952@gmail.com` | EVM `0x8C2c97795aaBbf63839d5C155b2C754db46D2ff6`
