# Agentic IT incident triage copilot

**Type:** Educational portfolio prototype | **Business owner:** IT operations / incident manager

## Business problem

Reduce manually gathering incident, service and runbook information before escalation.

## Data and scope

Three fictional incidents, service status and runbook records, plus unknown incident ID.

## Architecture and implementation

A bounded read-only tool loop uses a deterministic planner offline or an optional local LLM. Allowlist, ordering, duplicate checks and max three steps enforce safety.

```
Business input → Data preparation / retrieval → Model or workflow → Validated output → Human decision
```

Source: [incident_agent.py](incident_agent.py)

## Run

From the repository root:

```bash
python workbench.py agent
```

After configuring an installed local Ollama model (see [main README](../README.md#optional-local-llm-setup)):

```bash
python workbench.py agent --llm
```

The standard run uses the offline baseline and does not invoke an LLM.

## Evaluation

Offline routed 3/3 and escalated unknown incident; zero real actions. Mocked malicious tool plan blocked; no real LLM integration tested.

These results reflect simulated inputs only, not a production benchmark.

## Decision support and limitations

Return a proposed escalation and human approval state, never execute a change.

## Path to production

Integrate authorized read-only monitoring, incident management identity controls, policy checks, trace review and realistic evaluation.
