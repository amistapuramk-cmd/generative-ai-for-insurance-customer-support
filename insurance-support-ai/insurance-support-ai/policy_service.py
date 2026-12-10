"""Mock policy lookup. Replace with a real CRM / policy-admin API call."""
import json, re
from pathlib import Path

_POLICIES = json.loads((Path(__file__).parent / "data" / "policies.json").read_text(encoding="utf-8"))
POLICY_RE = re.compile(r"\bPOL-\d{4}\b", re.I)

def find_policy_number(text):
    m = POLICY_RE.search(text or "")
    return m.group(0).upper() if m else None

def get_policy(number):
    return _POLICIES.get(number)
