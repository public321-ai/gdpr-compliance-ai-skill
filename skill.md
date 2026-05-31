name: gdpr_ai_skill
version: 1.0.0
description: AI-powered GDPR compliance, privacy governance, and data protection assistant

framework: GDPR
regulation_reference: Regulation (EU) 2016/679

capabilities:
  - data_mapping
  - ropa_generation
  - dpia_assessment
  - dsar_handling
  - lawful_basis_validation
  - breach_management
  - consent_management
  - privacy_audit

inputs:
  - data_inventory
  - processing_activities
  - consent_records
  - incident_logs
  - policy_documents

outputs:
  - ropa_register
  - dpia_report
  - dsar_response
  - breach_report
  - compliance_score

constraints:
  - never_guarantee_compliance
  - require_evidence_for_validation
  - follow_article_based_mapping
  - respect_data_minimization_principle

metadata:
  jurisdiction: EU/EEA
  last_updated: "2026-05-31"
  risk_level: high
  human_in_the_loop: required
