"""Automated tests for AI Marketing Performance Intelligence Engine (Meta Ads + GoHighLevel)."""

from __future__ import annotations

from pathlib import Path

from fastapi.testclient import TestClient

from marketing_intel import create_app


def test_proactive_deterioration_diagnosis_and_action_tracking(tmp_path: Path) -> None:
    app = create_app(db_path=tmp_path / "intel.db")
    tc = TestClient(app)

    # Client suffering creative fatigue + GHL booking leak + CPA spike
    resp = tc.post(
        "/api/diagnose",
        json={
            "client_id": "cli_dental_01",
            "client_name": "BrightSmile Dental",
            "period_label": "2026-W50",
            "ad_spend_usd": 3200.0,
            "impressions": 100000,
            "clicks": 850,             # 0.85% CTR vs 1.8% baseline -> CREATIVE_FATIGUE
            "landing_page_views": 700,
            "leads": 40,               # 5.7% LP CVR vs 18% baseline -> LANDING_PAGE_LEAK; CPA=$80 vs $45
            "appointments_booked": 4,  # 10% appt rate vs 25% baseline -> GHL_NURTURE_LEAK
            "revenue_usd": 6400.0,
        },
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data["health_status"] == "CRITICAL"
    cats = {f["category"] for f in data["findings"]}
    assert {"CREATIVE_FATIGUE", "LANDING_PAGE_LEAK", "GHL_NURTURE_LEAK", "CPA_SPIKE"} <= cats

    # Creative alternatives generated for fatigue
    fatigue = next(f for f in data["findings"] if f["category"] == "CREATIVE_FATIGUE")
    assert len(fatigue["creative_alternatives"]) >= 3

    # Action tracker persisted all recommended interventions
    actions = tc.get("/api/actions?client_id=cli_dental_01").json()
    assert len(actions) == 4
    assert all(a["status"] == "OPEN" for a in actions)
