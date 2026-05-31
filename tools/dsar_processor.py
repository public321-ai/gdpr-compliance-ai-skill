#!/usr/bin/env python3
"""
DSAR Processor Tool
Handles Data Subject Access Requests per Articles 12-23.
"""

import json
import uuid
from datetime import datetime, timedelta
from typing import Dict, Optional


class DSARProcessor:
    def __init__(self):
        self.requests = {}

    def intake(self, request_type: str, channel: str, data_subject_id: str,
               scope: Optional[str] = None) -> str:
        request_id = str(uuid.uuid4())[:8]
        received = datetime.now()
        deadline = received + timedelta(days=30)

        self.requests[request_id] = {
            "request_id": request_id,
            "request_type": request_type,
            "received_date": received.isoformat(),
            "deadline_date": deadline.isoformat(),
            "channel": channel,
            "data_subject": {
                "identifier": data_subject_id,
                "verified": False,
                "verification_method": None
            },
            "scope": scope or "all",
            "systems_queried": [],
            "data_found": False,
            "exceptions_applied": [],
            "response_draft": None,
            "response_sent": False,
            "extension_applied": False,
            "status": "received"
        }
        return request_id

    def verify_identity(self, request_id: str, method: str) -> bool:
        if request_id not in self.requests:
            return False
        self.requests[request_id]["data_subject"]["verified"] = True
        self.requests[request_id]["data_subject"]["verification_method"] = method
        self.requests[request_id]["status"] = "processing"
        return True

    def log_system_query(self, request_id: str, system_name: str):
        if request_id in self.requests:
            self.requests[request_id]["systems_queried"].append(system_name)

    def apply_exception(self, request_id: str, article: str, justification: str):
        if request_id in self.requests:
            self.requests[request_id]["exceptions_applied"].append({
                "article": article,
                "justification": justification
            })

    def set_response_draft(self, request_id: str, draft: str):
        if request_id in self.requests:
            self.requests[request_id]["response_draft"] = draft
            self.requests[request_id]["status"] = "response_draft"

    def send_response(self, request_id: str) -> Dict:
        if request_id not in self.requests:
            return {"error": "Request not found"}

        req = self.requests[request_id]
        req["response_sent"] = True
        req["response_date"] = datetime.now().isoformat()
        req["status"] = "completed"

        return {
            "request_id": request_id,
            "response_sent": True,
            "response_date": req["response_date"],
            "deadline_met": datetime.now() <= datetime.fromisoformat(req["deadline_date"]),
            "exceptions_count": len(req["exceptions_applied"])
        }

    def apply_extension(self, request_id: str, reason: str) -> bool:
        if request_id not in self.requests:
            return False
        req = self.requests[request_id]
        new_deadline = datetime.fromisoformat(req["deadline_date"]) + timedelta(days=60)
        req["deadline_date"] = new_deadline.isoformat()
        req["extension_applied"] = True
        req["extension_reason"] = reason
        req["status"] = "processing"
        return True

    def get_status(self, request_id: str) -> Optional[Dict]:
        return self.requests.get(request_id)

    def export_all(self) -> str:
        return json.dumps(list(self.requests.values()), indent=2)


if __name__ == "__main__":
    processor = DSARProcessor()
    rid = processor.intake("access", "email", "user@example.com", "all personal data")
    processor.verify_identity(rid, "ID document + selfie")
    processor.log_system_query(rid, "CRM")
    processor.log_system_query(rid, "HR System")
    processor.set_response_draft(rid, "Dear user, please find your data attached...")
    result = processor.send_response(rid)
    print(json.dumps(result, indent=2))
