# Personal Data Breach Report

**Breach ID**: BR-2026-012
**Discovery Date**: 2026-05-28 09:15 UTC
**Classification**: Confidentiality
**Severity**: High

---

## 1. Incident Summary

On 2026-05-28, unauthorized access to the customer database was detected via compromised service account credentials. The attacker accessed customer contact and order data between 2026-05-26 and 2026-05-28.

## 2. Affected Data

| Category | Approximate Subjects | Special Categories | Children |
|----------|---------------------|-------------------|----------|
| Contact details (name, email, phone) | 5,200 | No | No |
| Order history | 5,200 | No | No |
| Partial payment data (last 4 digits) | 5,200 | No | No |

## 3. Risk Assessment

- **Risk to rights and freedoms**: Likely — contact data enables phishing; order history reveals purchasing patterns
- **High risk**: Yes — large-scale exposure of identifiable data with potential for financial fraud

## 4. Notifications

| Party | Status | Date | Method |
|-------|--------|------|--------|
| Supervisory Authority (DPA) | Completed | 2026-05-29 | Online portal |
| Affected data subjects | Completed | 2026-05-30 | Email + website banner |

## 5. Root Cause

Compromised service account with excessive privileges. MFA was not enforced for API accounts.

## 6. Remediation

| Action | Owner | Status | Due Date |
|--------|-------|--------|----------|
| Revoke compromised credentials | Security Team | Completed | 2026-05-28 |
| Enforce MFA on all API accounts | Security Team | In Progress | 2026-06-07 |
| Access review and least-privilege audit | Security Team | Planned | 2026-06-14 |
| External forensic investigation | Incident Response | In Progress | 2026-06-10 |
| Customer credit monitoring offer | Legal | Completed | 2026-05-30 |

## 7. Documentation

All evidence preserved. Incident timeline, logs, and communications archived per Article 33.5.
