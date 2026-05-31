#!/usr/bin/env python3
"""
Privacy Risk Scoring Tool
Calculates privacy risk scores based on GDPR criteria.
"""

import json
from typing import Dict, List


class PrivacyRiskScorer:
    FACTORS = {
        "data_sensitivity": {
            "basic": 1,
            "contact": 2,
            "financial": 3,
            "health": 4,
            "biometric": 5,
            "genetic": 5,
            "criminal": 4
        },
        "data_subject_vulnerability": {
            "general_public": 1,
            "employees": 2,
            "children": 4,
            "vulnerable_adults": 5
        },
        "processing_scale": {
            "small": 1,
            "medium": 2,
            "large": 3,
            "very_large": 4
        },
        "technology_novelty": {
            "established": 1,
            "moderate": 2,
            "novel": 3,
            "experimental": 4
        },
        "cross_border": {
            "none": 0,
            "eea": 1,
            "adequate_country": 1,
            "non_adequate_with_safeguards": 2,
            "non_adequate_no_safeguards": 4
        }
    }

    def __init__(self):
        self.assessments = {}

    def score(self, assessment_id: str, data_sensitivity: List[str],
              data_subjects: List[str], scale: str, technology: str,
              cross_border: str, mitigations: List[str]) -> Dict:

        sensitivity_score = max(self.FACTORS["data_sensitivity"].get(s, 1) for s in data_sensitivity)
        subject_score = max(self.FACTORS["data_subject_vulnerability"].get(s, 1) for s in data_subjects)
        scale_score = self.FACTORS["processing_scale"].get(scale, 1)
        tech_score = self.FACTORS["technology_novelty"].get(technology, 1)
        border_score = self.FACTORS["cross_border"].get(cross_border, 0)

        inherent_risk = (sensitivity_score * 0.3 +
                        subject_score * 0.25 +
                        scale_score * 0.2 +
                        tech_score * 0.15 +
                        border_score * 0.1)

        mitigation_reduction = min(len(mitigations) * 0.5, 3.0)
        residual_risk = max(1.0, inherent_risk - mitigation_reduction)

        if residual_risk >= 4.0:
            level = "critical"
        elif residual_risk >= 3.0:
            level = "high"
        elif residual_risk >= 2.0:
            level = "medium"
        else:
            level = "low"

        requires_dpia = (
            sensitivity_score >= 4 or
            subject_score >= 4 or
            (scale_score >= 3 and tech_score >= 2) or
            border_score >= 3
        )

        result = {
            "assessment_id": assessment_id,
            "inherent_risk_score": round(inherent_risk, 2),
            "residual_risk_score": round(residual_risk, 2),
            "risk_level": level,
            "requires_dpia": requires_dpia,
            "factors": {
                "data_sensitivity": sensitivity_score,
                "data_subjects": subject_score,
                "scale": scale_score,
                "technology": tech_score,
                "cross_border": border_score
            },
            "mitigations_applied": mitigations,
            "mitigation_reduction": mitigation_reduction
        }

        self.assessments[assessment_id] = result
        return result

    def get_assessment(self, assessment_id: str) -> Dict:
        return self.assessments.get(assessment_id, {})


if __name__ == "__main__":
    scorer = PrivacyRiskScorer()
    result = scorer.score(
        assessment_id="ASSESS-001",
        data_sensitivity=["contact", "financial"],
        data_subjects=["general_public"],
        scale="large",
        technology="established",
        cross_border="non_adequate_with_safeguards",
        mitigations=["encryption", "pseudonymization", "access_control", "audit_logging"]
    )
    print(json.dumps(result, indent=2))
