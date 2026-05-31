# Data Protection Impact Assessment

**DPIA ID**: DPIA-2026-001
**Status**: Approved
**Version**: 1.0
**Date**: 2026-05-31

---

## 1. Processing Description

| Field | Details |
|-------|---------|
| **Nature** | AI-based automated CV screening and candidate ranking |
| **Scope** | All job applicants for technical roles in EU/EEA |
| **Context** | Online application portal with resume upload |
| **Purposes** | Efficient candidate shortlisting, bias reduction |

**Triggers**: Automated decision-making, profiling, new technology (NLP/ML)

---

## 2. Necessity & Proportionality

The processing is necessary for the stated purpose of efficient recruitment at scale.
Alternatives considered: manual screening (not scalable), rule-based filtering (less accurate).
Data minimization: Only CV content and application form fields are processed; no social media scraping.

---

## 3. Risk Assessment

| Risk ID | Description | Likelihood | Severity | Impact |
|---------|-------------|------------|----------|--------|
| R-001 | Algorithmic bias against protected groups | Medium | High | Discrimination, reputational damage |
| R-002 | Incorrect rejection of qualified candidates | Medium | Medium | Missed opportunity, individual harm |
| R-003 | Data retention beyond necessary period | Low | Medium | Unnecessary data exposure |

---

## 4. Mitigation Measures

| Measure | Category | Target Risks | Effectiveness |
|---------|----------|--------------|---------------|
| Annual bias audit by external party | Organizational | R-001 | High |
| Human-in-the-loop for final decisions | Organizational | R-001, R-002 | High |
| Retention limited to 12 months post-role fill | Technical | R-003 | High |
| Pseudonymization during model training | Technical | R-001, R-002 | Medium |

---

## 5. Residual Risk

**Overall Residual Risk**: Medium

After mitigation, algorithmic bias risk is reduced but requires ongoing monitoring.
Human review of all automated outputs ensures no solely automated decisions with legal effects.

---

## 6. Consultation

- **DPO Consulted**: Yes — Opinion: DPIA adequate, recommend annual review
- **Supervisory Authority Consulted**: No — Not required under national law for this processing type
