"""NLP routing for multilingual enterprise help-desk messages."""
import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, f1_score
from common import SEED

TITLE="Service desk ticket routing — NLP"
TRAIN={
"network":["VPN cannot connect","Wi-Fi stops every hour","packet loss on corporate network","VPN-Verbindung schlägt fehl","Netzwerk langsam","WLAN verbindet nicht","DNS lookup fails","office internet unreachable","network gateway timeout"],
"identity":["password reset needed","cannot sign in to account","MFA verification fails","Passwort zurücksetzen","Anmeldung nicht möglich","Zwei-Faktor Anmeldung defekt","locked out of application","user access denied","login authentication error"],
"billing":["invoice shows wrong price","incorrect subscription charge","refund for duplicate payment","Rechnung enthält Fehler","Zahlung doppelt gebucht","falsche Abbuchung","billing dispute on statement","payment amount incorrect","credit note requested"],
"application":["application crashes when opening","export report button is broken","mobile app freezes","Anwendung stürzt ab","Bericht kann nicht exportiert werden","Software reagiert nicht","dashboard blank after update","file upload error","application feature not responding"],
}
TEST={
"network":["VPN tunnel drops when I connect","WLAN Verbindung sehr langsam","DNS cannot resolve internal host","packet loss on office Wi-Fi"],
"identity":["MFA code rejected at login","Passwort und Anmeldung funktionieren nicht","account locked after sign-in attempts","user access authentication failed"],
"billing":["duplicate charge on invoice","falsche Zahlung auf Rechnung","request refund for double billing","invoice payment amount wrong"],
"application":["report export crashes the application","Software stürzt beim Öffnen ab","mobile dashboard freezes","upload file fails in app"],
}
def run(use_llm=False):
    training=[(text,label) for label,seq in TRAIN.items() for text in seq]
    testing=[(text,label) for label,seq in TEST.items() for text in seq]
    texts,labels=zip(*training); x,y=zip(*testing)
    model=make_pipeline(TfidfVectorizer(analyzer="char_wb",ngram_range=(2,4),min_df=1),LogisticRegression(C=8,max_iter=400,random_state=SEED))
    model.fit(texts,labels); pred=model.predict(x)
    examples=["VPN disconnected after update","MFA code does not work","Rechnung doppelt bezahlt","The application is slow to open","Please help"]
    proba=model.predict_proba(examples); idx=proba.argmax(axis=1); probs=proba.max(axis=1)
    return {"project":TITLE,"data":"Small, manually authored synthetic English/German ticket examples.",
            "evaluation":{"macro_f1":float(f1_score(y,pred,average="macro")),"test_count":len(y),
                          "class_order":model.classes_.tolist(),"confusion_matrix":confusion_matrix(y,pred,labels=model.classes_).tolist()},
            "split":"Distinct fixed held-out messages, no duplicates.",
            "examples":[{"message":m,"proposed_queue":str(model.classes_[i]) if p>=.55 else "human_triage","confidence":round(float(p),3)} for m,i,p in zip(examples,idx,probs)],
            "decision":"Route known issues; unknown or low-confidence messages go to a human queue. Small synthetic test is not a production benchmark."}
