"""Comprehensive 7-test suite for AI Marketing Performance Intelligence Engine (Meta Ads + GoHighLevel)."""

from __future__ import annotations

from pathlib import Path

from fastapi.testclient import TestClient

from marketing_intel import create_app


def test_proactive_deterioration_diagnosis_and_action_tracking(tmp_path: Path) -> None:
    app = create_app(db_path=tmp_path / "intel.db")
    tc = TestClient(app)

    resp = tc.post(
        "/api/diagnose",
        json={
            "client_id": "cli_dental_01",
            "client_name": "BrightSmile Dental",
            "period_label": "2026-W50",
            "ad_spend_usd": 3200.0,
            "impressions": 100000,
            "clicks": 850,
            "landing_page_views": 700,
            "leads": 40,
            "appointments_booked": 4,
            "revenue_usd": 6400.0,
        },
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data["health_status"] == "CRITICAL"
    cats = {f["category"] for f in data["findings"]}
    assert {"CREATIVE_FATIGUE", "LANDING_PAGE_LEAK", "GHL_NURTURE_LEAK", "CPA_SPIKE"} <= cats

    fatigue = next(f for f in data["findings"] if f["category"] == "CREATIVE_FATIGUE")
    assert len(fatigue["creative_alternatives"]) >= 3

    actions = tc.get("/api/actions?client_id=cli_dental_01").json()
    assert len(actions) == 4
    assert all(a["status"] == "OPEN" for a in actions)


def test_healthy_funnel_returns_healthy_status_and_zero_alerts(tmp_path: Path) -> None:
    app = create_app(db_path=tmp_path / "healthy.db")
    tc = TestClient(app)

    resp = tc.post(
        "/api/diagnose",
        json={
            "client_id": "cli_medspa_02",
            "client_name": "Glow MedSpa",
            "period_label": "2026-W50",
            "ad_spend_usd": 1500.0,
            "impressions": 50000,
            "clicks": 1500,
            "landing_page_views": 1200,
            "leads": 300,
            "appointments_booked": 100,
            "revenue_usd": 15000.0,
        },
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data["health_status"] == "HEALTHY"
    assert data["findings"] == []
    assert tc.get("/api/actions?client_id=cli_medspa_02").json() == []


def test_zero_impression_and_zero_lead_edge_case_does_not_divide_by_zero(tmp_path: Path) -> None:
    app = create_app(db_path=tmp_path / "zero.db")
    tc = TestClient(app)

    resp = tc.post(
        "/api/diagnose",
        json={
            "client_id": "cli_new_03",
            "client_name": "New Launch",
            "period_label": "2026-W50",
            "ad_spend_usd": 0.0,
            "impressions": 0,
            "clicks": 0,
            "landing_page_views": 0,
            "leads": 0,
            "appointments_booked": 0,
            "revenue_usd": 0.0,
        },
    )
    assert resp.status_code == 200
    assert "health_status" in resp.json()


def test_roas_and_cpa_metrics_are_computed_accurately(tmp_path: Path) -> None:
    app = create_app(db_path=tmp_path / "metrics.db")
    tc = TestClient(app)

    resp = tc.post(
        "/api/diagnose",
        json={
            "client_id": "cli_hvac_04",
            "client_name": "Apex HVAC",
            "period_label": "2026-W50",
            "ad_spend_usd": 2000.0,
            "impressions": 80000,
            "clicks": 2000,
            "landing_page_views": 1600,
            "leads": 50,
            "appointments_booked": 15,
            "revenue_usd": 8000.0,
        },
    )
    assert resp.status_code == 200
    kpis = resp.json().get("kpis", {})
    assert round(kpis["roas"], 2) == 4.0
    assert round(kpis["cpa_usd"], 2) == 40.0


def test_actions_filter_isolates_multiple_clients(tmp_path: Path) -> None:
    app = create_app(db_path=tmp_path / "multi.db")
    tc = TestClient(app)

    for cid in ("cli_a", "cli_b"):
        tc.post(
            "/api/diagnose",
            json={
                "client_id": cid,
                "client_name": cid.upper(),
                "period_label": "2026-W50",
                "ad_spend_usd": 2500.0,
                "impressions": 100000,
                "clicks": 500,
                "landing_page_views": 400,
                "leads": 10,
                "appointments_booked": 1,
                "revenue_usd": 1000.0,
            },
        )

    acts_a = tc.get("/api/actions?client_id=cli_a").json()
    acts_b = tc.get("/api/actions?client_id=cli_b").json()
    acts_all = tc.get("/api/actions").json()
    assert len(acts_a) >= 1 and all(a["client_id"] == "cli_a" for a in acts_a)
    assert len(acts_b) >= 1 and all(a["client_id"] == "cli_b" for a in acts_b)
    assert len(acts_all) == len(acts_a) + len(acts_b)


def test_invalid_payload_returns_422_validation_error(tmp_path: Path) -> None:
    app = create_app(db_path=tmp_path / "val.db")
    tc = TestClient(app)
    resp = tc.post("/api/diagnose", json={"client_id": "incomplete_only"})
    assert resp.status_code == 422


def test_single_bottleneck_landing_page_leak_detected(tmp_path: Path) -> None:
    app = create_app(db_path=tmp_path / "lp.db")
    tc = TestClient(app)

    resp = tc.post(
        "/api/diagnose",
        json={
            "client_id": "cli_lp_05",
            "client_name": "Landing Leak Co",
            "period_label": "2026-W50",
            "ad_spend_usd": 1000.0,
            "impressions": 50000,
            "clicks": 1500,
            "landing_page_views": 1200,
            "leads": 30,
            "appointments_booked": 12,
            "revenue_usd": 6000.0,
        },
    )
    assert resp.status_code == 200
    cats = {f["category"] for f in resp.json()["findings"]}
    assert "LANDING_PAGE_LEAK" in cats
    assert "CREATIVE_FATIGUE" not in cats
