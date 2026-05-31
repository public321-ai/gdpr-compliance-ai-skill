#!/usr/bin/env python3
"""
RoPA Builder Tool
Generates and validates Records of Processing Activities per GDPR Article 30.
"""

import json
import uuid
from datetime import datetime
from typing import List, Dict, Optional


class RoPAEntry:
    def __init__(self, role: str, purposes: List[str], data_subjects: List[str],
                 personal_data: List[str], recipients: List[Dict], retention: str,
                 security: str, controller_name: Optional[str] = None,
                 processor_name: Optional[str] = None):
        self.entry_id = str(uuid.uuid4())[:8]
        self.role = role
        self.controller_name = controller_name
        self.processor_name = processor_name
        self.purposes = purposes
        self.data_subjects = data_subjects
        self.personal_data = personal_data
        self.recipients = recipients
        self.retention = retention
        self.security = security
        self.last_reviewed = datetime.now().isoformat()

    def to_dict(self) -> Dict:
        return {
            "entry_id": self.entry_id,
            "role": self.role,
            "controller_name": self.controller_name,
            "processor_name": self.processor_name,
            "purposes": self.purposes,
            "data_subjects": self.data_subjects,
            "personal_data": self.personal_data,
            "recipients": self.recipients,
            "retention": self.retention,
            "security": self.security,
            "last_reviewed": self.last_reviewed
        }


class RoPABuilder:
    def __init__(self, organization_name: str, contact: str, dpo_contact: str):
        self.ropa_id = str(uuid.uuid4())
        self.organization = {
            "name": organization_name,
            "contact": contact,
            "dpo_contact": dpo_contact
        }
        self.entries: List[RoPAEntry] = []

    def add_entry(self, entry: RoPAEntry) -> str:
        self.entries.append(entry)
        return entry.entry_id

    def validate_entry(self, entry: RoPAEntry) -> List[str]:
        errors = []
        if entry.role == "controller" and not entry.controller_name:
            errors.append("Controller name required for controller role")
        if entry.role == "processor" and not entry.processor_name:
            errors.append("Processor name required for processor role")
        if not entry.purposes:
            errors.append("At least one purpose required")
        if not entry.data_subjects:
            errors.append("Data subjects required")
        if not entry.personal_data:
            errors.append("Personal data categories required")
        if not entry.retention:
            errors.append("Retention period or criteria required")
        if not entry.security:
            errors.append("Security measures description required")
        return errors

    def export_json(self) -> str:
        return json.dumps({
            "ropa_id": self.ropa_id,
            "organization": self.organization,
            "entries": [e.to_dict() for e in self.entries]
        }, indent=2)

    def export_csv(self) -> str:
        lines = ["entry_id,role,controller_name,processor_name,purposes,data_subjects,personal_data,retention,security,last_reviewed"]
        for e in self.entries:
            lines.append(f"{e.entry_id},{e.role},{e.controller_name or ''},{e.processor_name or ''},"
                        f"{';'.join(e.purposes)},{';'.join(e.data_subjects)},{';'.join(e.personal_data)},"
                        f"{e.retention},{e.security},{e.last_reviewed}")
        return "\n".join(lines)


if __name__ == "__main__":
    builder = RoPABuilder("Example Corp", "privacy@example.com", "dpo@example.com")
    entry = RoPAEntry(
        role="controller",
        purposes=["HR payroll processing"],
        data_subjects=["employees"],
        personal_data=["name", "address", "bank_details", "tax_id"],
        recipients=[{"name": "Payroll Provider Ltd", "category": "processor", "country": "Germany"}],
        retention="Duration of employment + 7 years (tax law)",
        security="Encryption at rest, role-based access, audit logging",
        controller_name="Example Corp"
    )
    errors = builder.validate_entry(entry)
    if errors:
        print("Validation errors:", errors)
    else:
        builder.add_entry(entry)
        print(builder.export_json())
