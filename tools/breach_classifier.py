#!/usr/bin/env python3
"""
Breach Classifier Tool
Classifies personal data breaches per Articles 33-34.
"""

import json
import uuid
from datetime import datetime, timedelta
from typing import Dict, List


class BreachClassifier:
    def __init__(self):
        self.breaches = {}

    def classify(self, description: str, categories: List[str],
                 subjects_approximate: int, special_categories: bool,
                 children_affected: bool, discovery_date: str) -> Dict:

        breach_id = str(uuid.uuid4())[:8]
        discovery = datetime.fromisoformat(discovery_date)
        deadline = discovery + timedelta(hours=72)

        risk_to_rights = self._assess_risk(categories, subjects_approximate,
                                           special_categories, children_affected)
        high_risk = self._is_high_risk(risk_to_rights, categories, subjects_approximate,
                                       special_categories, children_affected)

        self.breaches[breach_id] = {
            "breach_id": breach_id,
            "discovery_date": discovery.isoformat(),
            "notification_deadline": deadline.isoformat(),
            "classification": self._classify_type(description),
            "severity": self._severity(risk_to_rights, subjects_approximate),
            "affected_data": {
                "categories": categories,
                "subjects_approximate": subjects_approximate,
                "special_categories": special_categories,
                "children_affected": children_affected
            },
            "risk_assessment": {
                "to_rights_freedoms": risk_to_rights,
                "to_high_risk": "yes" if high_risk else "no",
                "justification": self._justification(risk_to_rights, high_risk)
            },
            "notifications": {
                "dpa_notified": False,
                "subjects_notified": False
            },
            "remediation": [],
            "documentation_complete": False
        }

        return self.breaches[breach_id]

    def _assess_risk(self, categories, subjects, special, children):
        score = 0
        if "financial" in categories or "health" in categories:
            score += 2
        if special:
            score += 2
        if children:
            score += 1
        if subjects > 1000:
            score += 1
        if subjects > 100000:
            score += 2

        if score >= 4:
            return "likely"
        elif score >= 2:
            return "possible"
        return "unlikely"

    def _is_high_risk(self, risk, categories, subjects, special, children):
        if risk == "likely":
            return True
        if special and subjects > 100:
            return True
        if children and subjects > 100:
            return True
        if "biometric" in categories or "genetic" in categories:
            return True
        return False

    def _classify_type(self, description: str) -> str:
        desc = description.lower()
        if any(w in desc for w in ["encrypt", "unintended", "unauthorized access"]):
            return "confidentiality"
        if any(w in desc for w in ["alter", "modify", "integrity"]):
            return "integrity"
        if any(w in desc for w in ["down", "unavailable", "ransomware", "deletion"]):
            return "availability"
        return "combination"

    def _severity(self, risk, subjects):
        if risk == "likely" and subjects > 10000:
            return "critical"
        if risk == "likely":
            return "high"
        if risk == "possible":
            return "medium"
        return "low"

    def _justification(self, risk, high_risk):
        parts = [f"Risk to rights: {risk}"]
        if high_risk:
            parts.append("High risk threshold met")
        return "; ".join(parts)

    def add_remediation(self, breach_id: str, action: str, owner: str, due_date: str):
        if breach_id in self.breaches:
            self.breaches[breach_id]["remediation"].append({
                "action": action,
                "status": "planned",
                "owner": owner,
                "due_date": due_date
            })

    def notify_dpa(self, breach_id: str, dpa_name: str):
        if breach_id in self.breaches:
            self.breaches[breach_id]["notifications"]["dpa_notified"] = True
            self.breaches[breach_id]["notifications"]["dpa_notification_date"] = datetime.now().isoformat()
            self.breaches[breach_id]["notifications"]["dpa_name"] = dpa_name

    def notify_subjects(self, breach_id: str):
        if breach_id in self.breaches:
            self.breaches[breach_id]["notifications"]["subjects_notified"] = True
            self.breaches[breach_id]["notifications"]["subjects_notification_date"] = datetime.now().isoformat()

    def get_breach(self, breach_id: str) -> Dict:
        return self.breaches.get(breach_id, {})


if __name__ == "__main__":
    classifier = BreachClassifier()
    result = classifier.classify(
        description="Unauthorized access to customer database",
        categories=["contact", "financial"],
        subjects_approximate=5000,
        special_categories=False,
        children_affected=False,
        discovery_date="2026-05-31T10:00:00"
    )
    print(json.dumps(result, indent=2))
