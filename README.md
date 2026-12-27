# AI Customer Support Intelligence System

A multi-agent customer support workflow built with the **OpenAI Agents SDK**. A supervisor agent classifies customer complaints and routes them to specialist agents. Input guardrails validate requests, Pydantic models define structured outputs and shared state, and function tools record routing and resolution details.

## Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Agents](#agents)
- [Workflow](#workflow)
- [Shared State and Tools](#shared-state-and-tools)
- [Guardrails](#guardrails)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Setup](#setup)
- [Example Requests](#example-requests)
- [Current Scope and Limitations](#current-scope-and-limitations)
- [Future Improvements](#future-improvements)
- [Learning Outcomes](#learning-outcomes)

## Overview

Traditional support bots often handle every request through one general-purpose assistant. This project explores a multi-agent approach in which different support domains are handled by dedicated agents.

The **Supervisor Agent** receives a complaint, identifies its category, and hands it off to one of four specialists: Billing, Technical Support, General Inquiry, or Refund & Returns. The agents return structured responses, while shared context records the support workflow's state.

## Features

- Supervisor-based complaint classification and routing.
- Specialist agents for four customer-support categories.
- Agent handoffs using the OpenAI Agents SDK.
- Input guardrails for the supervisor and specialist agents.
- Pydantic structured output models.
- Shared run context for tracking support state.
- Function tools for updating routing and resolution details.
- Asynchronous execution using `asyncio`.

## Architecture

```mermaid
flowchart TD
    A[Customer Complaint] --> B[Supervisor Input Guardrail]
    B --> C[Supervisor Agent]
    C --> D{Classify Complaint}
    D --> E[Billing Agent]
    D --> F[Technical Support Agent]
    D --> G[General Inquiry Agent]
    D --> H[Refund and Returns Agent]
    E --> I[Specialist Guardrail]
    F --> I
    G --> I
    H --> I
    I --> J[Specialist Response]
    J --> K[Update Resolution State Tool]
    C --> L[Update Routing State Tool]
    K --> M[Shared Support State]
    L --> M
    J --> N[Structured Output]
```

## Agents

### Supervisor Agent
- Receives and analyzes customer complaints.
- Selects the most appropriate specialist.
- Hands off the conversation instead of solving specialist queries itself.
- Uses `update_routing_state` to record the category, assigned agent, and processing status.
- Uses the SDK's `RECOMMENDED_PROMPT_PREFIX` in its handoff instructions.

### Billing Agent
Handles duplicate charges, payments, invoices, and billing questions. It is instructed not to claim a payment has been refunded or changed unless an actual tool confirms the action.

### Technical Support Agent
Analyzes technical problems and provides troubleshooting guidance.

### General Inquiry Agent
Answers general customer questions and information requests.

### Refund & Returns Agent
Handles refund, return, and replacement inquiries. It must not claim a refund or replacement is complete without confirmation from a real transaction tool.

## Workflow

1. A customer submits a complaint.
2. The supervisor input guardrail validates whether the request is relevant to customer support.
3. The Supervisor Agent identifies the complaint category.
4. `update_routing_state` records the category and assigned specialist and sets the status to `processing`.
5. The Supervisor Agent hands off the request to the selected specialist.
6. The specialist's input guardrail validates the request for its domain.
7. The specialist prepares a response.
8. `update_resolution_state` stores the response and supplied status.
9. The run returns a structured result.

## Shared State and Tools

The `SupportState` Pydantic model is passed as the Agents SDK run context.

| Field | Purpose |
|---|---|
| `complaint` | Original customer complaint |
| `category` | Classified support category |
| `agent_assigned` | Selected specialist |
| `final_response` | Specialist's response |
| `status` | Workflow status; initially `pending` |

Two function tools update this context:

- `update_routing_state`: updates category, assigned agent, and status (`processing`).
- `update_resolution_state`: updates the final response and status.

The `Structure` Pydantic model defines the final output fields: complaint, final response, state, assigned agent, and category.

**State is currently held in memory for the duration of a run. It is not persisted to a database.**

## Guardrails

`customer_support_agent/Guardrails/input.py` defines reusable input guardrails. Each guardrail agent returns a Pydantic result with:

- `is_input_valid`: whether the input passes validation.
- `reason`: explanation when the input is invalid.

The `create_input_guardrail()` factory creates guardrails for the supervisor, billing, technical support, refunds, and general inquiries. Invalid inputs trigger the Agents SDK guardrail tripwire mechanism.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.11+ | Application language |
| OpenAI Agents SDK | Agents, handoffs, tools, guardrails, and execution |
| Pydantic | Structured outputs and state models |
| asyncio | Asynchronous execution |
| uv | Project/dependency management configuration |

The agent requirements file also lists `ddgs`, although a search workflow is not demonstrated in the inspected implementation.

## Project Structure

```text
AI-Customer-Support-Intelligence-System/
├── customer_support_agent/
│   ├── Agents/
│   │   ├── supervisor.py
│   │   ├── billing_agent.py
│   │   ├── technical_support.py
│   │   ├── general_support.py
│   │   └── refund_agent.py
│   ├── Guardrails/
│   │   └── input.py
│   ├── Tools/
│   │   └── tools.py
│   └── requirements.txt
├── src/
│   └── ai_customer_support_intelligence_system/
│       └── __init__.py
├── design.excalidraw
├── pyproject.toml
├── .python-version
├── .gitignore
└── README.md
```

## Setup

### Prerequisites
- Python 3.11 or later.
- An OpenAI API key and a model/provider configuration supported by your installed Agents SDK.
- Git.

### 1. Clone the repository

```bash
git clone https://github.com/jillasrivardhan/AI-Customer-Support-Intelligence-System.git
cd AI-Customer-Support-Intelligence-System
```

### 2. Create and activate a virtual environment

**Windows PowerShell**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r customer_support_agent/requirements.txt
```

### 4. Configure the API key

**Windows PowerShell**
```powershell
$env:OPENAI_API_KEY="your-api-key"
```

**macOS / Linux**
```bash
export OPENAI_API_KEY="your-api-key"
```

Do not commit API keys or other secrets to the repository.

### 5. Run the demonstration

The current demonstration entry point is `customer_support_agent/Agents/supervisor.py`. **Resolve the circular imports described below before running it.** After that refactor, ensure both the repository root and agent directory are on `PYTHONPATH`.

**Windows PowerShell**
```powershell
$env:PYTHONPATH=".;customer_support_agent/Agents"
python customer_support_agent/Agents/supervisor.py
```

**macOS / Linux**
```bash
PYTHONPATH=.:customer_support_agent/Agents python customer_support_agent/Agents/supervisor.py
```

The script currently contains a sample complaint about a duplicate subscription charge.

## Example Requests

| Customer message | Expected specialist |
|---|---|
| "I was charged twice for my subscription." | Billing Agent |
| "The application crashes when I open it." | Technical Support Agent |
| "How does this feature work?" | General Inquiry Agent |
| "I want to return my recent purchase." | Refund & Returns Agent |

These are intended routing examples, not verified automated test results.

## Current Scope and Limitations

This repository is a development/learning implementation. Important limitations in the inspected source:

- **Circular imports:** `supervisor.py` imports specialist modules, while those modules import `Structure` from `supervisor.py`. This can fail during module initialization. Move shared models into a separate module such as `customer_support_agent/Agents/schemas.py`.
- **State/tool import cycle:** `Tools/tools.py` imports `SupportState` from `supervisor.py`, contributing to the same cycle. Move `SupportState` into the shared schemas module too.
- **No persistent storage:** support state is not saved between runs.
- **No customer-facing API or UI:** the inspected implementation is a Python script, not a deployed web service.
- **No real billing/refund integration:** current tools update in-memory support state; they do not process payments, refunds, or replacements.
- **No automated test suite** was present in the inspected repository tree.
- **Provider/model configuration:** verify the model configuration required by your installed Agents SDK version.

An agent-generated message is not proof that a real customer account or transaction has been changed.

## Future Improvements

- Extract shared Pydantic models into a schemas module and remove circular imports.
- Add unit and integration tests for routing, guardrails, handoffs, and state updates.
- Persist tickets and conversation history in a database.
- Expose the workflow through a FastAPI backend and add a customer-facing UI.
- Add authentication, authorization, and role-based access control.
- Integrate verified order, billing, and refund APIs with appropriate human approval.
- Add escalation to a human support representative.
- Add structured logging, tracing, monitoring, and robust error handling.
- Evaluate routing accuracy and response quality with test datasets.
- Add rate limits, input-size limits, and prompt-injection safeguards.

## Learning Outcomes

This project provides practical exposure to:

- Multi-agent system architecture.
- Supervisor and specialist agent patterns.
- Handoffs with the OpenAI Agents SDK.
- Input guardrails and tripwire handling.
- Pydantic structured outputs.
- Shared context between agents.
- Function tools for workflow state updates.
- Domain-specific AI support workflows.

## Author

**Srivardhan**

- GitHub: [@jillasrivardhan](https://github.com/jillasrivardhan)
- Repository: [AI Customer Support Intelligence System](https://github.com/jillasrivardhan/AI-Customer-Support-Intelligence-System)

---

If you find this project useful, consider giving the repository a star. Suggestions and contributions are welcome.
