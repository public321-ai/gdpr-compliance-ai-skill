# API Specification

## Base URL
`/api/v1/gdpr`

## Authentication
API key required in header: `X-API-Key`

## Endpoints

### Data Inventory

**POST** `/inventory`
- Body: `data_inventory.schema.json`
- Response: `201 Created` with validation report

**GET** `/inventory/{id}`
- Response: Dataset details

### RoPA

**POST** `/ropa`
- Body: RoPA entry
- Response: `201 Created` with `entry_id`

**GET** `/ropa`
- Response: Full register

**PUT** `/ropa/{id}`
- Body: Updated entry
- Response: `200 OK`

### DPIA

**POST** `/dpia/check`
- Body: Processing description
- Response: `{ requires_dpia: bool, triggers: [] }`

**POST** `/dpia`
- Body: Full DPIA payload
- Response: `201 Created` with risk assessment

### DSAR

**POST** `/dsar`
- Body: Request intake
- Response: `201 Created` with `request_id` and deadline

**GET** `/dsar/{id}/status`
- Response: Current status and timeline

**POST** `/dsar/{id}/response`
- Body: Response draft
- Response: `200 OK`

### Breach

**POST** `/breach/classify`
- Body: Breach description
- Response: Classification and notification requirements

**POST** `/breach/{id}/notify-dpa`
- Body: DPA details
- Response: `200 OK`

**POST** `/breach/{id}/notify-subjects`
- Response: `200 OK`

### Consent

**POST** `/consent`
- Body: Consent record
- Response: `201 Created` with `consent_id`

**GET** `/consent/{id}/verify`
- Response: `{ valid: bool, ... }`

**POST** `/consent/{id}/withdraw`
- Response: `200 OK`

### Risk Scoring

**POST** `/risk/score`
- Body: Risk factors and mitigations
- Response: `{ inherent_risk, residual_risk, level, requires_dpia }`

## Error Codes

| Code | Meaning |
|------|---------|
| 400 | Validation error (schema mismatch) |
| 401 | Unauthorized |
| 404 | Resource not found |
| 422 | Business logic error (e.g., invalid lawful basis) |
| 500 | Internal error |

## Rate Limits
- 100 requests/minute per API key
