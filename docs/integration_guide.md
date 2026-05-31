# Integration Guide

## Supported Platforms

- OpenAI GPTs (Custom GPTs)
- LangChain / LangGraph agents
- Microsoft Copilot Studio
- Google Vertex AI agents
- Custom Python agent frameworks

## Integration Steps

### 1. Load Skill Configuration

Import `skill.yaml` to register capabilities, inputs, outputs, and constraints.

### 2. Register Prompts

Load all `.md` files from `prompts/` as system or few-shot prompts. Map by article or use case.

### 3. Validate with Schemas

Use JSON schemas in `schemas/` to validate:
- Data inventory submissions
- RoPA entries
- DPIA outputs
- DSAR records
- Breach reports
- Lawful basis assessments

### 4. Execute Tools

Import Python modules from `tools/` for:
- Automated RoPA generation
- DPIA risk calculation
- DSAR timeline tracking
- Consent record management
- Breach classification
- Privacy risk scoring

### 5. Map to Frameworks

Use `mappings/` to align GDPR requirements with:
- ISO 27001
- NIST CSF 2.0
- SOC 2
- CIS Controls
- HIPAA

## Example: LangChain Integration

```python
from langchain.agents import Tool, AgentExecutor
from tools.ropa_builder import RoPABuilder
from tools.dpia_engine import DPIAEngine

tools = [
    Tool(
        name="RoPA Builder",
        func=RoPABuilder(...).export_json,
        description="Generate Records of Processing Activities"
    ),
    Tool(
        name="DPIA Engine",
        func=DPIAEngine().requires_dpia,
        description="Assess if DPIA is required"
    )
]

# Load prompts from prompts/ directory
# Initialize agent with GDPR master prompt
```

## Security Considerations

- Do not expose actual personal data in tool inputs
- Hash or pseudonymize data subject identifiers
- Log all agent actions for accountability
- Restrict tool access to authorized personnel
