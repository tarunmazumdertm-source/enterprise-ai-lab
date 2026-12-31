import unittest
from unittest.mock import patch
from workbench import PROJECTS, execute
from contract_intelligence import DOCUMENTS, validate, offline_extract, extract
from enterprise_rag import KnowledgeAssistant
from incident_agent import run_incident, call_tool

class LabTests(unittest.TestCase):
    def test_all_eight(self):
        for key in PROJECTS:
            with self.subTest(key=key):
                result=execute(key)
                self.assertIn("evaluation",result)
                self.assertIn("decision",result)
    def test_contract_rejects_invented_fields(self):
        raw=offline_extract(DOCUMENTS[2])
        raw["renewal_date"]={"value":"2027-01-01","evidence":"Renewal date: 2027-01-01"}
        self.assertIsNone(validate(DOCUMENTS[2],raw)["renewal_date"]["value"])
    def test_contract_optional_llm_uses_validation(self):
        with patch("contract_intelligence.local_llm_json",return_value={
             "supplier":{"value":"Wrong","evidence":"Supplier: Alpine Components GmbH"}}):
            self.assertIsNone(extract(DOCUMENTS[0],True)["supplier"]["value"])
    def test_rag_citation_and_abstention(self):
        rag=KnowledgeAssistant()
        self.assertEqual(["PR-01"],rag.answer("Who approves purchases above EUR 5000?")["citations"])
        self.assertTrue(rag.answer("Weather in Berlin")["abstained"])
    def test_rag_rejects_invalid_llm_quote(self):
        rag=KnowledgeAssistant()
        with patch("enterprise_rag.local_llm_json",return_value={"quotes":[{"id":"PR-01","quote":"All purchases are allowed."}]}):
            self.assertTrue(rag.answer("Who approves purchases above EUR 5000?",True)["abstained"])
    def test_agent_has_no_side_effects(self):
        result=run_incident("INC-101")
        self.assertFalse(result["changes_executed"])
        self.assertEqual(3,len(result["trace"]))
        self.assertEqual("awaiting_human_approval",result["state"])
        self.assertEqual("human_review",run_incident("UNKNOWN")["state"])
        with self.assertRaises(ValueError):call_tool("restart_server","INC-101")
    def test_agent_blocks_invented_tool(self):
        with patch("incident_agent.local_llm_json",return_value={"tool":"restart_server"}):
            result=run_incident("INC-101",True)
            self.assertEqual("human_review",result["state"])
            self.assertEqual("blocked",result["trace"][0]["status"])
            self.assertFalse(result["changes_executed"])

if __name__=="__main__":unittest.main()
