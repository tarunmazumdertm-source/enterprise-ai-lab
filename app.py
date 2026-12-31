"""Optional Streamlit gallery for the eight offline demonstrations."""
import streamlit as st
from workbench import PROJECTS, LLM_PROJECTS, execute

st.set_page_config(page_title="Enterprise AI Lab",page_icon="🧪",layout="wide")
st.title("Enterprise AI Lab")
st.caption("Eight reproducible business AI prototypes • synthetic data • human review")
labels={
"maintenance":"Industrial predictive maintenance","forecast":"Retail demand forecasting",
"invoice":"Invoice anomaly detection","churn":"Subscription churn",
"tickets":"Multilingual service desk routing","contract":"LLM contract intelligence",
"rag":"Enterprise knowledge RAG","agent":"Agentic IT incident triage"}
key=st.sidebar.selectbox("Business case",list(PROJECTS),format_func=labels.get)
use_llm=st.sidebar.checkbox("Use configured local Ollama model",disabled=key not in LLM_PROJECTS)
st.info("Educational demonstration only. Synthetic data, no production or confidential data. Optional LLM mode requires a local Ollama instance.")
st.header(labels[key])
if st.button("Run demo",type="primary"):
    try:
        with st.spinner("Running the reproducible demo…"):
            result=execute(key,use_llm)
        st.write(result.get("data",""))
        if "mode" in result:st.caption(result["mode"])
        st.subheader("Evaluation")
        st.json(result["evaluation"])
        st.subheader("Example outputs")
        for field in ("example_reviews","example_forecast","examples"):
            if field in result:
                if isinstance(result[field],list) and result[field] and all(isinstance(v,dict) for v in result[field]):
                    if any(isinstance(v, (list,dict)) for item in result[field] for v in item.values()):
                        st.json(result[field])
                    else:st.dataframe(result[field],use_container_width=True)
                else:st.json(result[field])
        st.subheader("Decision support")
        st.write(result["decision"])
        with st.expander("Full result"):st.json(result)
    except Exception as exc:
        st.error(f"Cannot run demo: {exc}")
