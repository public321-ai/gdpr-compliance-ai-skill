#!/usr/bin/env python3
"""
DPIA Engine Tool
Assesses whether a DPIA is required and generates the assessment per Article 35.
"""

import json
import uuid
from datetime import datetime
from typing import List, Dict


class DPIAEngine:
    MANDATORY_TRIGGERS = [
        "systematic_profiling",
        "automated_decision_making",
        "large_scale_special_categories",
        "large_scale_systematic_monitoring",
        "children_marketing_profiling",
        "new_technology",
        "vulnerable_subjects"
    ]

    def __init__(self):
        self.dpia_id = str(uuid.uuid4())[:8]
        self.created_date = datetime.now().isoformat()

    def requires_dpia(self, processing: Dict) -> Dict:
        triggers = []
        if processing.get("systematic_monitoring") and processing.get("profiling"):
            triggers.append("systematic_profiling")
        if processing.get("automated_decision_making") and processing.get("legal_or_significant_effects"):
            triggers.append("automated_decision_making")
        if processing.get("large_scale") and processing.get("special_categories"):
            triggers.append("large_scale_special_categories")
        if processing.get("large_scale") and processing.get("systematic_monitoring"):
            triggers.append("large_scale_systematic_monitoring")
        if processing.get("children") and processing.get("marketing_or_profiling"):
            triggers.append("children_marketing_profiling")
        if processing.get("new_technology"):
            triggers.append("new_technology")
        if processing.get("vulnerable_subjects"):
            triggers.append("vulnerable_subjects")

        return {
            "requires_dpia": len(triggers) > 0,
            "triggers": triggers,
            "recommendation": "Mandatory DPIA required" if triggers else "DPIA not mandatory; consider voluntary assessment for high-risk processing"
        }

    def generate_dpia(self, processing: Dict, risks: List[Dict],
                      mitigations: List[Dict]) -> Dict:
        result = self.requires_dpia(processing)

        risk_matrix = []
        for risk in risks:
            score = self._calculate_risk_score(risk.get("likelihood"), risk.get("severity"))
            risk_matrix.append({
                "risk_id": risk.get("risk_id"),
                "description": risk.get("description"),
                "score": score,
                "level": self._risk_level(score)
            })

        residual_risks = []
        for risk in risk_matrix:
            applicable_mitigations = [m for m in mitigations if risk["risk_id"] in m.get("target_risks", [])]
            new_score = max(0, risk["score"] - len(applicable_mitigations) * 2)
            residual_risks.append({
                "risk_id": risk["risk_id"],
                "residual_score": new_score,
                "level": self._risk_level(new_score)
            })

        overall_residual = max([r["level"] for r in residual_risks]) if residual_risks else "low"

        return {
            "dpia_id": self.dpia_id,
            "status": "draft",
            "created_date": self.created_date,
            "requires_dpia": result["requires_dpia"],
            "triggers": result["triggers"],
            "processing_description": processing,
            "risk_assessment": risk_matrix,
            "mitigation_measures": mitigations,
            "residual_risks": residual_risks,
            "overall_residual_risk": overall_residual,
            "dpo_consulted": False,
            "sa_consulted": False
        }

    def _calculate_risk_score(self, likelihood: str, severity: str) -> int:
        mapping = {"low": 1, "medium": 2, "high": 3}
        return mapping.get(likelihood, 1) * mapping.get(severity, 1)

    def _risk_level(self, score: int) -> str:
        if score <= 2:
            return "low"
        elif score <= 6:
            return "medium"
        else:
            return "high"


if __name__ == "__main__":
    engine = DPIAEngine()
    processing = {
        "nature": "AI-based recruitment screening",
        "scope": "All job applicants in EU",
        "context": "Automated CV parsing and scoring",
        "purposes": ["Candidate evaluation"],
        "automated_decision_making": True,
        "profiling": True,
        "systematic_monitoring": True,
        "large_scale": True,
        "special_categories": False,
        "new_technology": True,
        "vulnerable_subjects": False,
        "children": False
    }
    result = engine.requires_dpia(processing)
    print(json.dumps(result, indent=2))
