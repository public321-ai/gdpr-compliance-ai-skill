# Workflow

## Standard Compliance Workflow

### Phase 1: Discovery
1. **Data Inventory** → Map all personal data processing
2. **RoPA Build** → Document all activities per Article 30
3. **Lawful Basis Map** → Validate each processing purpose

### Phase 2: Assessment
4. **DPIA Trigger Check** → Identify high-risk processing
5. **DPIA Execution** → Assess and mitigate risks
6. **Security Review** → Map controls to Article 32

### Phase 3: Operational
7. **DSAR Handling** → Process subject rights requests
8. **Consent Management** → Maintain and audit consent records
9. **Breach Response** → Detect, classify, notify

### Phase 4: Assurance
10. **Compliance Audit** → Periodic review against all articles
11. **Risk Scoring** → Quantify and track privacy risks
12. **Continuous Improvement** → Update registers and controls

## Decision Trees

### Is a DPIA Required?
```
Does processing involve:
├── Systematic profiling? → YES
├── Automated decisions with legal effects? → YES
├── Large-scale special categories? → YES
├── Large-scale public monitoring? → YES
├── Children + marketing/profiling? → YES
└── New technology + other risk factor? → YES
```

### Breach Notification Path
```
Breach discovered
├── Risk to rights unlikely? → Document only
├── Risk to rights likely?
│   ├── High risk? → Notify DPA + Subjects (72h)
│   └── Not high risk? → Notify DPA only (72h)
```

## Review Cadence

- RoPA: Annual or upon significant change
- DPIA: Before processing launch + annual review
- Data Inventory: Quarterly
- Privacy Policy: Upon material change or annually
