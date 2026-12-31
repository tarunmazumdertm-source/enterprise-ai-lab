# LLM procurement contract intelligence

**Type:** Educational portfolio prototype | **Business owner:** Procurement analyst / contract operations

## Business problem

Identify amounts, payment conditions, notice periods and renewal dates without reading every document manually.

## Data and scope

Three fictional structured text agreements; deliberately absent fields and one adversarial instruction. No actual contracts.

## Architecture and implementation

Optional local Ollama LLM emits JSON; evidence must exactly match a supported source line. Offline regex baseline runs without a model.

```
Business input → Data preparation / retrieval → Model or workflow → Validated output → Human decision
```

Source: [contract_intelligence.py](contract_intelligence.py)

## Run

From the repository root:

```bash
python workbench.py contract
```

After configuring an installed local Ollama model (see [main README](../README.md#optional-local-llm-setup)):

```bash
python workbench.py contract --llm
```

The standard run uses the offline baseline and does not invoke an LLM.

## Evaluation

Offline exact field match 15/15 on three fixtures, including null values. Real LLM integration not tested; unit tests mock invalid output.

These results reflect simulated inputs only, not a production benchmark.

## Decision support and limitations

Analyst reviews source evidence and missing values. No legal analysis or automated approval.

## Path to production

Add authorized contracts with diverse formatting, OCR, schema validation and larger annotated evaluation; verify dates and document provenance.
