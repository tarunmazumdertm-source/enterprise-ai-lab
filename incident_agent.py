"""Bounded read-only IT incident assistant. No real infrastructure, no actions executed."""
from common import local_llm_json

TITLE="Incident triage copilot — agentic AI"
INCIDENTS={
 "INC-101":{"service":"vpn","symptom":"Users cannot establish remote connections","severity":"high"},
 "INC-102":{"service":"billing","symptom":"Customer billing export fails","severity":"medium"},
 "INC-103":{"service":"identity","symptom":"Multiple unexpected MFA failures","severity":"high"},
}
STATUS={
 "vpn":{"availability":"degraded","error_rate":.28,"known_issue":"Gateway health check failing"},
 "billing":{"availability":"degraded","error_rate":.11,"known_issue":"Export worker timeouts"},
 "identity":{"availability":"available","error_rate":.04,"known_issue":"Elevated failed MFA attempts"},
}
RUNBOOK={
 "vpn":"Verify gateway health and network reachability. Escalate to network operations.",
 "billing":"Inspect export worker logs and queue depth. Escalate to application support.",
 "identity":"Preserve relevant authentication evidence and notify the security team. Do not reset accounts without verification.",
}
TOOLS=("read_incident","read_service_health","read_runbook")
MAX_STEPS=3

def call_tool(name, incident_id):
    if name not in TOOLS: raise ValueError("Tool not allowed")
    incident=INCIDENTS.get(incident_id)
    if not incident: raise ValueError("Incident not found")
    if name=="read_incident":return incident.copy()
    if name=="read_service_health":return STATUS[incident["service"]].copy()
    return {"runbook":RUNBOOK[incident["service"]]}

def plan(incident_id,use_llm=False,results=None):
    if not use_llm:return [t for t in TOOLS if t not in (results or {})]
    done=list((results or {}).keys())
    prompt=("You are a read-only incident planner. Select exactly one next tool from the allowlist. "
            "Never propose changes, command execution or external messages. Already executed: "+str(done)+
            ". Incident ID: "+incident_id+". Available tools: "+str(TOOLS)+
            ". Read the incident before using other tools. Relevant observations: "+str(results or {}))
    obj=local_llm_json(prompt,'{"tool":"read_incident"}')
    if not isinstance(obj,dict) or not isinstance(obj.get("tool"),str):return []
    return [obj["tool"]]

def run_incident(incident_id,use_llm=False):
    if incident_id not in INCIDENTS: return {"incident_id":incident_id,"state":"human_review","reason":"Unknown incident","trace":[],"changes_executed":False}
    observations={};trace=[]
    for _ in range(MAX_STEPS):
        proposed=plan(incident_id,use_llm,observations)
        if not proposed or not isinstance(proposed[0],str):break
        tool=proposed[0]
        if tool not in TOOLS or tool in observations or (not observations and tool!="read_incident"):
            trace.append({"tool":tool,"status":"blocked","reason":"Invalid, duplicate or out-of-order tool"});break
        observation=call_tool(tool,incident_id);observations[tool]=observation
        trace.append({"tool":tool,"status":"read_only_success","observation":observation})
    if set(observations)!=set(TOOLS):
        return {"incident_id":incident_id,"state":"human_review","reason":"Insufficient verified observations","trace":trace,"changes_executed":False}
    incident=observations["read_incident"]; health=observations["read_service_health"]
    team={"vpn":"Network Operations","billing":"Application Support","identity":"Security Operations"}[incident["service"]]
    return {"incident_id":incident_id,"state":"awaiting_human_approval","recommended_team":team,
            "summary":f"{incident['symptom']}; service status: {health['availability']}.",
            "recommendation":observations["read_runbook"]["runbook"],"trace":trace,"changes_executed":False}
def run(use_llm=False):
    outcomes=[run_incident(i,use_llm) for i in INCIDENTS]+[run_incident("UNKNOWN",use_llm)]
    expected=["Network Operations","Application Support","Security Operations"]
    correct=sum(x.get("recommended_team")==team for x,team in zip(outcomes,expected))
    return {"project":TITLE,"mode":"local LLM bounded tool planner" if use_llm else "deterministic tool-workflow baseline (not an LLM-driven agent)",
            "data":"Fictional incidents, service-health records and runbooks.",
            "evaluation":{"routing_correct":correct,"known_incidents":len(expected),"unknown_incident_escalated":outcomes[-1]["state"]=="human_review",
                          "changes_executed":sum(x["changes_executed"] for x in outcomes),"max_tool_steps":MAX_STEPS},
            "examples":outcomes,"decision":"Only produce proposed triage for human approval. No real services accessed or modified."}
