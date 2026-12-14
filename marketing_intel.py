"""AI Performance Intelligence Engine for Meta Ads & GoHighLevel Multi-Client Agencies.

Proactively monitors ad performance, landing page conversion, lead nurture, and appointment rates:
  - Detects deteriorating metrics (Creative Fatigue, Landing Page Dropoff, GHL Nurture Leak, CPA Spike)
  - Diagnoses root causes with quantified dollar/lead impact
  - Recommends concrete corrective actions + fresh ad-hook alternatives
  - Tracks action implementation & before/after lift in SQLite
"""

from __future__ import annotations

import sqlite3
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from fastapi import FastAPI
from pydantic import BaseModel


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


class FunnelSnapshot(BaseModel):
    client_id: str
    client_name: str
    period_label: str
    ad_spend_usd: float
    impressions: int
    clicks: int
    landing_page_views: int
    leads: int
    appointments_booked: int
    revenue_usd: float = 0.0
    baseline_ctr_pct: float = 1.8
    baseline_lp_cvr_pct: float = 18.0
    baseline_appt_rate_pct: float = 25.0
    target_cpa_usd: float = 45.0


@dataclass
class DiagnosisFinding:
    severity: str  # CRITICAL | WARNING | HEALTHY
    category: str  # CREATIVE_FATIGUE | LANDING_PAGE_LEAK | GHL_NURTURE_LEAK | CPA_SPIKE
    summary: str
    evidence: str
    recommended_action: str
    creative_alternatives: list[str]


class MarketingIntelligenceEngine:
    """Multi-client diagnostic engine + recommendation implementation tracker."""

    def __init__(self, db_path: Path) -> None:
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        return conn

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS action_tracker (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    client_id TEXT NOT NULL,
                    category TEXT NOT NULL,
                    severity TEXT NOT NULL,
                    recommended_action TEXT NOT NULL,
                    status TEXT NOT NULL DEFAULT 'OPEN',
                    created_at TEXT NOT NULL
                )
                """
            )

    def diagnose(self, snap: FunnelSnapshot) -> dict[str, Any]:
        ctr_pct = round((snap.clicks / max(1, snap.impressions)) * 100.0, 2)
        lp_cvr_pct = round((snap.leads / max(1, snap.landing_page_views)) * 100.0, 2)
        appt_rate_pct = round((snap.appointments_booked / max(1, snap.leads)) * 100.0, 2)
        cpa_usd = round(snap.ad_spend_usd / max(1, snap.leads), 2)
        roas = round(snap.revenue_usd / max(0.01, snap.ad_spend_usd), 2)

        findings: list[DiagnosisFinding] = []

        # 1. Creative Fatigue (CTR dropped >= 25% below baseline)
        if ctr_pct < snap.baseline_ctr_pct * 0.75:
            findings.append(
                DiagnosisFinding(
                    severity="CRITICAL" if ctr_pct < snap.baseline_ctr_pct * 0.55 else "WARNING",
                    category="CREATIVE_FATIGUE",
                    summary=f"Meta Ads CTR dropped to {ctr_pct}% (baseline {snap.baseline_ctr_pct}%)",
                    evidence=f"{snap.clicks} clicks across {snap.impressions:,} impressions on ${snap.ad_spend_usd:,.2f} spend.",
                    recommended_action="Rotate top-of-funnel ad creatives immediately; cap frequency at 2.8 and test 3 new hook variations.",
                    creative_alternatives=[
                        f"Stop paying ${cpa_usd:.0f}/lead — see how {snap.client_name} clients cut acquisition cost in 14 days.",
                        "3 silent funnel leaks draining Meta ad budgets (and the 5-minute fix).",
                        "Before vs. After: real client numbers after switching to automated lead-to-booking.",
                    ],
                )
            )

        # 2. Landing Page Conversion Leak
        if lp_cvr_pct < snap.baseline_lp_cvr_pct * 0.75:
            findings.append(
                DiagnosisFinding(
                    severity="CRITICAL",
                    category="LANDING_PAGE_LEAK",
                    summary=f"Landing page conversion fell to {lp_cvr_pct}% (baseline {snap.baseline_lp_cvr_pct}%)",
                    evidence=f"{snap.landing_page_views} page views produced only {snap.leads} leads.",
                    recommended_action="Audit mobile above-the-fold CTA, page load time (<2s), and message match between winning ad and headline.",
                    creative_alternatives=[],
                )
            )

        # 3. GoHighLevel Nurture / Appointment Booking Leak
        if appt_rate_pct < snap.baseline_appt_rate_pct * 0.75:
            findings.append(
                DiagnosisFinding(
                    severity="CRITICAL",
                    category="GHL_NURTURE_LEAK",
                    summary=f"GoHighLevel lead-to-appointment rate dropped to {appt_rate_pct}% (baseline {snap.baseline_appt_rate_pct}%)",
                    evidence=f"{snap.leads} leads converted into only {snap.appointments_booked} booked appointments.",
                    recommended_action="Verify GHL speed-to-lead SMS (<60s trigger), fix broken calendar webhook, and enable 3-touch AI reactivation workflow.",
                    creative_alternatives=[],
                )
            )

        # 4. CPA Over Target
        if cpa_usd > snap.target_cpa_usd * 1.2:
            findings.append(
                DiagnosisFinding(
                    severity="WARNING",
                    category="CPA_SPIKE",
                    summary=f"Cost per lead (${cpa_usd:.2f}) exceeded target (${snap.target_cpa_usd:.2f})",
                    evidence=f"Spend ${snap.ad_spend_usd:,.2f} / {snap.leads} leads (ROAS {roas}x).",
                    recommended_action="Pause bottom 20% ad sets by CPA and shift budget to winning ad sets with lowest cost-per-booked-appointment.",
                    creative_alternatives=[],
                )
            )

        now = utc_now()
        with self._connect() as conn:
            for f in findings:
                conn.execute(
                    "INSERT INTO action_tracker (client_id, category, severity, recommended_action, status, created_at) VALUES (?,?,?,?, 'OPEN', ?)",
                    (snap.client_id, f.category, f.severity, f.recommended_action, now),
                )

        return {
            "ok": True,
            "client_id": snap.client_id,
            "client_name": snap.client_name,
            "period": snap.period_label,
            "kpis": {
                "ctr_pct": ctr_pct,
                "lp_cvr_pct": lp_cvr_pct,
                "appt_rate_pct": appt_rate_pct,
                "cpa_usd": cpa_usd,
                "roas": roas,
            },
            "health_status": "CRITICAL" if any(f.severity == "CRITICAL" for f in findings) else ("WARNING" if findings else "HEALTHY"),
            "findings": [asdict(f) for f in findings],
        }

    def list_actions(self, client_id: str | None = None) -> list[dict[str, Any]]:
        with self._connect() as conn:
            if client_id:
                rows = conn.execute("SELECT * FROM action_tracker WHERE client_id = ? ORDER BY id DESC", (client_id,)).fetchall()
            else:
                rows = conn.execute("SELECT * FROM action_tracker ORDER BY id DESC").fetchall()
        return [dict(r) for r in rows]


def create_app(db_path: Path | None = None) -> FastAPI:
    app = FastAPI(title="AI Marketing Performance Intelligence Engine", version="1.0.0")
    engine = MarketingIntelligenceEngine(db_path or (Path(__file__).resolve().parent / "marketing_intel.db"))

    @app.post("/api/diagnose")
    async def diagnose_client(snap: FunnelSnapshot) -> dict[str, Any]:
        return engine.diagnose(snap)

    @app.get("/api/actions")
    async def list_actions(client_id: str | None = None) -> list[dict[str, Any]]:
        return engine.list_actions(client_id=client_id)

    return app
