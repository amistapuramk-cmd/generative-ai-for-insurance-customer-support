import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
os.environ.pop("ANTHROPIC_API_KEY", None)
from knowledge_base import KnowledgeBase
from policy_service import find_policy_number, get_policy
from chatbot import InsuranceChatbot, mask_pii

def test_kb_search():
    assert KnowledgeBase().search("how do I file a claim")[0]["topic"] == "file a claim"

def test_policy_lookup():
    assert find_policy_number("status of pol-1001 please") == "POL-1001"
    assert get_policy("POL-1001")["status"] == "Active"

def test_pii_mask():
    assert "REDACTED" in mask_pii("my card 4111111111111111")

def test_escalation_offline():
    r = InsuranceChatbot().reply([], "I want to file a complaint about my claim")
    assert r["escalate"] is True
