"""Run individual AI business case demos or all eight as JSON."""
import argparse
import importlib
import json
from pathlib import Path
from common import json_ready

PROJECTS={
"maintenance":"predictive_maintenance",
"forecast":"demand_forecasting",
"invoice":"invoice_anomaly",
"churn":"churn_prediction",
"tickets":"ticket_routing",
"contract":"contract_intelligence",
"rag":"enterprise_rag",
"agent":"incident_agent",
}
LLM_PROJECTS={"contract","rag","agent"}
def execute(key,use_llm=False):
    if key not in PROJECTS: raise ValueError(f"Unknown project: {key}")
    m=importlib.import_module(""+PROJECTS[key])
    return json_ready(m.run(use_llm=use_llm and key in LLM_PROJECTS))
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project",choices=["all"]+list(PROJECTS))
    parser.add_argument("--llm",action="store_true",help="Use configured local Ollama only for contract, RAG and agent")
    parser.add_argument("--output",type=Path,help="Optional JSON file")
    args=parser.parse_args()
    result={k:execute(k,args.llm) for k in PROJECTS} if args.project=="all" else execute(args.project,args.llm)
    result_s=json.dumps(result,indent=2,ensure_ascii=False,allow_nan=False)
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(result_s+"\n",encoding="utf-8")
    print(result_s)
if __name__=="__main__":main()
