#!/usr/bin/env python3
"""
Consent Manager Tool
Manages consent records per GDPR Article 7.
"""

import json
import uuid
import hashlib
from datetime import datetime
from typing import Dict, List, Optional


class ConsentRecord:
    def __init__(self, purpose: str, mechanism: str, data_subject_id: str,
                 granularity: Optional[List[str]] = None):
        self.consent_id = str(uuid.uuid4())[:12]
        self.purpose = purpose
        self.mechanism = mechanism
        self.data_subject_id = hashlib.sha256(data_subject_id.encode()).hexdigest()[:16]
        self.granularity = granularity or [purpose]
        self.given_date = datetime.now().isoformat()
        self.withdrawn = False
        self.withdrawal_date = None
        self.version = "1.0"
        self.ttl = None

    def withdraw(self):
        self.withdrawn = True
        self.withdrawal_date = datetime.now().isoformat()

    def to_dict(self) -> Dict:
        return {
            "consent_id": self.consent_id,
            "purpose": self.purpose,
            "mechanism": self.mechanism,
            "data_subject_hash": self.data_subject_id,
            "granularity": self.granularity,
            "given_date": self.given_date,
            "withdrawn": self.withdrawn,
            "withdrawal_date": self.withdrawal_date,
            "version": self.version
        }


class ConsentManager:
    def __init__(self):
        self.records: Dict[str, ConsentRecord] = {}

    def record_consent(self, purpose: str, mechanism: str, data_subject_id: str,
                       granularity: Optional[List[str]] = None) -> str:
        record = ConsentRecord(purpose, mechanism, data_subject_id, granularity)
        self.records[record.consent_id] = record
        return record.consent_id

    def withdraw_consent(self, consent_id: str) -> bool:
        if consent_id in self.records:
            self.records[consent_id].withdraw()
            return True
        return False

    def verify_consent(self, consent_id: str) -> Dict:
        if consent_id not in self.records:
            return {"valid": False, "reason": "Consent record not found"}

        record = self.records[consent_id]
        if record.withdrawn:
            return {"valid": False, "reason": "Consent withdrawn", "withdrawal_date": record.withdrawal_date}

        return {
            "valid": True,
            "purpose": record.purpose,
            "given_date": record.given_date,
            "granularity": record.granularity
        }

    def audit_by_subject(self, data_subject_id: str) -> List[Dict]:
        subject_hash = hashlib.sha256(data_subject_id.encode()).hexdigest()[:16]
        return [r.to_dict() for r in self.records.values() if r.data_subject_id == subject_hash]

    def audit_by_purpose(self, purpose: str) -> List[Dict]:
        return [r.to_dict() for r in self.records.values() if r.purpose == purpose]

    def export_all(self) -> str:
        return json.dumps([r.to_dict() for r in self.records.values()], indent=2)


if __name__ == "__main__":
    manager = ConsentManager()
    cid = manager.record_consent(
        purpose="Marketing emails",
        mechanism="Checkbox on signup form (unchecked by default)",
        data_subject_id="user@example.com",
        granularity=["Marketing emails", "Product updates"]
    )
    print("Consent recorded:", cid)
    print("Verification:", json.dumps(manager.verify_consent(cid), indent=2))
    manager.withdraw_consent(cid)
    print("After withdrawal:", json.dumps(manager.verify_consent(cid), indent=2))
