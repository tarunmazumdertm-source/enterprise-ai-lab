"""Identify voluntary churn risk for a subscription-service retention team."""
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from common import SEED, choose_threshold, classification_metrics

TITLE="Customer churn — subscription retention"

def make_data(n=4200):
    r=np.random.default_rng(SEED)
    tenure=r.integers(1,73,n); tickets=r.poisson(1.3,n); bills=r.normal(50,14,n).clip(10)
    usage_change=r.normal(0,.35,n); missed=r.binomial(1,.14,n); contract=r.binomial(1,.51,n)
    logit=-1.85-.027*tenure+.47*tickets+.012*bills-1.6*usage_change+.7*missed-.75*contract
    y=r.binomial(1,1/(1+np.exp(-logit)))
    return pd.DataFrame({"tenure_months":tenure,"support_tickets":tickets,"monthly_bill":bills,
                         "usage_change":usage_change,"late_payment":missed,"annual_contract":contract,"churn":y})

def run(use_llm=False):
    d=make_data(); f=[c for c in d.columns if c!="churn"]
    tr,rest=train_test_split(d,test_size=.4,stratify=d.churn,random_state=SEED)
    va,te=train_test_split(rest,test_size=.5,stratify=rest.churn,random_state=SEED)
    model=make_pipeline(StandardScaler(),LogisticRegression(max_iter=500,random_state=SEED)).fit(tr[f],tr.churn)
    th=choose_threshold(va.churn,model.predict_proba(va[f])[:,1],.65)
    prob=model.predict_proba(te[f])[:,1]
    x=te[f].copy();x["risk_score"]=prob;x["review"]=prob>=th
    coefs=model.named_steps["logisticregression"].coef_[0]
    return {"project":TITLE,"data":"Synthetic anonymized subscription records, no personal identifiers.",
            "evaluation":classification_metrics(te.churn,prob,th),
            "split":"Stratified train/validation/test; threshold selected only on validation.",
            "standardized_coefficients":dict(zip(f,np.round(coefs,3))),
            "example_reviews":x.nlargest(5,"risk_score").round(3).to_dict("records"),
            "decision":"Prioritize service improvement offers; do not make automated eligibility decisions."}
