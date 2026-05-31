# Architecture

## Overview

The GDPR AI Agent Skill is a modular compliance framework designed to integrate with AI agent platforms. It provides structured prompts, data schemas, control mappings, and automation tools for GDPR operationalization.

## Components

```
┌─────────────────┐
│   AI Agent Core  │
│  (LLM / Agent)   │
└────────┬────────┘
         │
    ┌────┴────┐
    │ skill.yaml │
    │ (Config)   │
    └────┬────┘
         │
    ┌────┴────┐
    │ Prompts  │
    │ (Context)│
    └────┬────┘
         │
    ┌────┴────┐
    │ Schemas  │
    │ (Validation)│
    └────┬────┘
         │
    ┌────┴────┐
    │  Tools   │
    │ (Logic)  │
    └────┬────┘
         │
    ┌────┴────┐
    │ Mappings │
    │ (Align)  │
    └─────────┘
```

## Data Flow

1. **Input**: User provides processing description, incident report, or policy draft
2. **Classification**: Agent identifies relevant GDPR articles via prompts
3. **Validation**: Input validated against JSON schemas
4. **Processing**: Tools generate registers, assessments, or responses
5. **Output**: Structured compliance artifacts with evidence requirements

## Design Principles

- **Article-based**: Every output maps to specific GDPR articles
- **Evidence-driven**: No compliance claim without supporting documentation
- **Minimal**: Data minimization applied to the agent itself
- **Transparent**: All reasoning steps are explainable
