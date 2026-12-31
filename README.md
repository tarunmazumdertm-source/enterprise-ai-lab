# Enterprise AI Lab

**Eight reproducible business AI prototypes** — practical decision support for industrial operations, retail, finance, customer service and enterprise IT.

These are newly created, educational portfolio demonstrations, not client deployments or claims of production experience. All data and policy documents are synthetic and fictional. The design combines business problem framing, reproducible code, evaluation, and clear human-review boundaries. The code was AI-assisted and is intended for review, learning and extension.

## Explore the projects

| Project | Business question | Technical method | Demonstrated evaluation* |
| :--- | :--- | :--- | :--- |
| [01 · Predictive maintenance](01-maintenance.md) | Which industrial assets need inspection first? | Random forest, asset-grouped validation | ROC AUC 0.788; recall 75.2%; precision 33.1% |
| [02 · Demand forecasting](02-demand-forecasting.md) | How much stock should a retailer plan for tomorrow? | Time-ordered gradient boosting | MAE 10.30 vs 14.31 units seasonal baseline |
| [03 · Invoice anomaly detection](03-invoice-anomaly.md) | Which invoices deserve manual review? | Isolation forest with review-capacity threshold | Recall 84.3%; precision 47.8% |
| [04 · Customer churn](04-churn.md) | Which subscribers may benefit from retention support? | Logistic regression, threshold calibration on validation | ROC AUC 0.756; recall 69.1% |
| [05 · Service desk routing](05-ticket-routing.md) | Which team should receive a German/English ticket? | Character TF-IDF and logistic regression | Macro F1 1.00 on 16 authored test messages |
| [06 · Contract intelligence](06-contract-intelligence.md) | Can procurement extract exact commercial terms? | Optional local LLM + source-line validation | Offline baseline 15/15 fields on 3 fixtures |
| [07 · Enterprise knowledge assistant](07-enterprise-rag.md) | Can employees find cited internal policy answers? | TF-IDF retrieval + optional local LLM | Offline top-1 7/7; abstention 2/2 |
| [08 · IT incident triage copilot](08-incident-agent.md) | How can IT operations collect evidence and propose a safe next step? | Bounded tool-use workflow + optional local LLM planner | Offline 3/3 routing; zero changes |

*Results shown are from one reproducible offline run on synthetic data and tiny curated evaluation fixtures. They are **not production accuracy, savings, ROI, or evidence of live client deployments**. In the LLM/RAG/agent projects, only the offline baseline and mocked LLM safety behavior were tested; no real model has been run or benchmarked. Different library versions can change numerical results.

## Run locally

Requires Python 3.10+ and the libraries in `requirements.txt`.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python workbench.py all --output outputs/demo-results.json
python -m unittest discover -v
```

To run one case:

```bash
python workbench.py maintenance
python workbench.py forecast
python workbench.py invoice
python workbench.py churn
python workbench.py tickets
python workbench.py contract
python workbench.py rag
python workbench.py agent
```

## Interactive gallery (optional)

```bash
pip install -r requirements-ui.txt
streamlit run app.py
```

The optional Streamlit UI presents the evaluation, sample outputs and decision boundary for each project. The command-line demos do not require Streamlit.

## Optional local LLM setup

The first five projects are classical ML. The final three are designed to work offline with a deterministic/extractive baseline or with a real, user-configured **local Ollama model**. They never require an external API key.

1. Install Ollama separately and download a suitable instruction-following model yourself.
2. Start the local Ollama server.
3. Set the environment variable to the exact model tag already installed:

```bash
export AI_LAB_OLLAMA_MODEL="YOUR_INSTALLED_MODEL_TAG"
python workbench.py contract --llm
python workbench.py rag --llm
python workbench.py agent --llm
```

The default endpoint is `http://127.0.0.1:11434`. Only localhost HTTP endpoints are allowed. A failed LLM call reports an error, rather than silently pretending an offline answer is model-generated. Outputs are treated as untrusted until validated. The optional LLM paths have not been integration-tested with a real model in this package; model quality, latency and availability depend on the local setup.

## Important boundaries

- **No confidential or customer data.** Replace the toy datasets only with authorized, privacy-reviewed data.
- **No real-world automated decisions.** Review flags, forecasts and recommendations are for people, not autonomous employment, financial, insurance, security or production decisions.
- **No automatic infrastructure changes.** The agent only reads simulated records; every tool call is allowlisted and bounded.
- **No invented citations.** Contract extraction and RAG require exact supporting source evidence.
- **Evaluation before production.** Time-ordered/asset-grouped splits and validation thresholds are examples; benchmark against relevant baseline models with realistic data and business costs.

## Repository structure

- Eight project Python files and `common.py` — independent implementations and shared helpers
- Numbered project Markdown files — business briefs, model choices, evaluation and production-readiness gaps
- `test_lab.py` — reproducibility and safety tests
- `workbench.py` — command-line runner
- `app.py` — optional interactive gallery
- `requirements.txt` — minimal runtime dependencies

## Test status

Eight offline demos executed successfully with Python 3.12. All seven automated test methods passed. This includes contract evidence validation, RAG source validation and abstention, and agent tool restrictions. See `evaluation.md` for the evaluation record.
