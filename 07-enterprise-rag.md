# Enterprise knowledge assistant using RAG

**Type:** Educational portfolio prototype | **Business owner:** IT service desk / employee enablement

## Business problem

Retrieve relevant policy evidence and answer common internal questions without guessing.

## Data and scope

Seven fictional internal policy texts, seven in-scope questions and two unrelated questions.

## Architecture and implementation

TF-IDF cosine similarity (top-k); fixed threshold rejects irrelevant queries. Offline extractive answer or optional local Ollama exact-quote selection with validation.

```
Business input → Data preparation / retrieval → Model or workflow → Validated output → Human decision
```

Source: [enterprise_rag.py](enterprise_rag.py)

## Run

From the repository root:

```bash
python workbench.py rag
```

After configuring an installed local Ollama model (see [main README](../README.md#optional-local-llm-setup)):

```bash
python workbench.py rag --llm
```

The standard run uses the offline baseline and does not invoke an LLM.

## Evaluation

Offline retrieval top-1 7/7 and hit@3 7/7; unrelated questions abstained 2/2. Tiny fictional sample; model-backed answer quality not tested.

These results reflect simulated inputs only, not a production benchmark.

## Decision support and limitations

Return exact cited policy sentences or abstain and refer to policy owners.

## Path to production

Add real authorized policy corpus, metadata/permissions, chunking and embedding retrieval, evaluation with adversarial and ambiguous questions.
