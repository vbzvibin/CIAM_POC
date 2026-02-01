# Technical Requirements: ForgeRock to Azure B2C Migration Tool

## Project Methodology

The migration tool follows a 10-step configuration-driven approach:

### 1. Foundation ("Required Checklist")

- **Conceptual Model**: Define a `canonical_model.yaml` as the single source of truth.
- **Rule Categorization**:
  - **BLOCKER**: Migration will fail.
  - **WARNING**: Risky but functional.
  - **INFO**: Best practice.

### 2. Access & Security

- **App Registration**: Read-only permissions (`Policy.Read.All`, `IdentityProvider.Read.All`).
- **Policy Retrieval**: Automated fetch via Microsoft Graph.

### 3. Parsing (Technical Core)

- **Deterministic Parsing**: Convert XML policies to structured JSON/Dict.
- **Normalization**: Standardize `ClaimsProviders`, `TechnicalProfiles`, `Metadata`.

### 4. Rule-Based Validation

- **Hard Rules**: Check for mandatory claims, technical profiles, and certificate references.
- **Pre-AI Check**: Filter out obvious errors deterministically before invoking LLMs.

### 5. AI-Assisted Reasoning

- **Role**: Explain _why_ a config is missing and suggest fixes.
- **Input**: specific missing element + XML context.
- **Output**: Risk explanation, Fix guidance, Best practices.

### 6. Readiness Scoring

- **Green**: No blockers.
- **Amber**: >=1 Warning.
- **Red**: >=1 Blocker.

### 7. Reporting

- **Formats**: Markdown, JSON.
- **Content**: Status, Summary, Detailed Missing Items, AI Recommendations.

### 8. Verification Strategy

- **Test Suite**: Run against "Known Good" and "Known Bad" policy sets.
- **Metrics**: Accuracy of detection, False positive rate.

### 9. Packaging

- **Delivery**: Streamlit Web Application ("Migration Studio").
- **CLI Option**: `b2c-validator validate ./policies/`.

### 10. Governance

- **Controls**: Manual execution, Engineer approval required for AI suggestions.

---

## AI Use-Case Backlog

### Epic 1: Configuration Validation & Readiness

- **UC-01: B2C Configuration Completeness Checker**: Validates policies against the checklist.
- **UC-02: Non-Prod vs Prod Drift Detection**: Compares environments to prevent regressions.
- **UC-03: Member-Specific Variation Analyzer**: Detects deviations from standard templates.

### Epic 2: Migration Acceleration & Automation

- **UC-04: ForgeRock → B2C Mapping Assistant**: Translates legacy IDP configs to B2C XML.
- **UC-05: B2C Policy Snippet Generator**: Generates XML blocks from form inputs.
- **UC-06: Migration Task Auto-Checklist**: Dynamic checklist generation per member complexity.

### Epic 3: Testing & Diagnostics Intelligence

- **UC-07: AI-Driven Handshake Failure Diagnosis**: Analyzes logs to identify root causes (certs, claims).
- **UC-08: Intelligent Test Journey Validator**: Validates User Journey logic flows.

### Epic 4: Knowledge Capture & Discovery Support

- **UC-09: Discovery Call Intelligence**: Extracts structured requirements from meeting notes.
- **UC-10: Migration Knowledge Base**: Q&A interface for migration patterns.

### Epic 5: Agentic & Autonomous Migration

- **UC-11: Semi-Autonomous Migration Agent**: Task runner for specific migration steps.
- **UC-12: End-to-End Migration Orchestrator**: High-level dashboard for fleet management.
