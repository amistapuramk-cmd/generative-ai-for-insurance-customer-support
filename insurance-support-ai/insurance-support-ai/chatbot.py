import os, re
from knowledge_base import KnowledgeBase
from policy_service import find_policy_number, get_policy

SYSTEM_PROMPT = """You are "Insura", a friendly and professional customer support assistant for an insurance company.

Rules:
- Answer using ONLY the CONTEXT provided (FAQ excerpts and policy data). If the answer isn't there, say so and offer to connect a human agent.
- Never approve, deny or promise claim outcomes, payouts, or underwriting decisions.
- Never invent policy terms, prices or dates.
- Do not ask for full card numbers, passwords or OTPs.
- Be concise (under 120 words), empathetic for accidents/loss, and end with a helpful next step.
- Reply in the language the customer uses."""

ESCALATION_WORDS = ["lawyer", "legal action", "sue", "complaint", "fraud", "ombudsman",
                    "unacceptable", "speak to human", "human agent", "talk to agent", "emergency"]

def mask_pii(text):
    text = re.sub(r"\b\d{13,16}\b", "[CARD-REDACTED]", text)
    return re.sub(r"\b\d{12}\b", "[ID-REDACTED]", text)

class InsuranceChatbot:
    def __init__(self):
        self.kb = KnowledgeBase()
        self.model = os.getenv("CLAUDE_MODEL", "claude-sonnet-5-5")
        self.client = None
        if os.getenv("ANTHROPIC_API_KEY"):
            import anthropic
            self.client = anthropic.Anthropic()

    def _build_context(self, message):
        parts = []
        for e in self.kb.search(message):
            parts.append(f"FAQ ({e['topic']}): {e['answer']}")
        number = find_policy_number(message)
        if number:
            p = get_policy(number)
            parts.append(f"POLICY {number}: {p}" if p else f"POLICY {number}: not found in system")
        return "\n".join(parts) or "No relevant context found."

    def _offline_reply(self, message, context):
        if context.startswith("No relevant"):
            return ("I'm not sure about that one. I can connect you with a human agent "
                    "at 1-800-555-0100. Could you tell me more about what you need?")
        return context.replace("FAQ (", "• (")

    def reply(self, history, message):
        message = mask_pii(message)
        escalate = any(w in message.lower() for w in ESCALATION_WORDS)
        context = self._build_context(message)

        if self.client is None:
            text = self._offline_reply(message, context) + "\n\n(Offline demo mode: set ANTHROPIC_API_KEY for AI replies.)"
        else:
            msgs = [{"role": h["role"], "content": h["content"]} for h in history[-10:]
                    if h.get("role") in ("user", "assistant")]
            msgs.append({"role": "user", "content": f"CONTEXT:\n{context}\n\nCUSTOMER MESSAGE:\n{message}"})
            resp = self.client.messages.create(
                model=self.model, max_tokens=500, system=SYSTEM_PROMPT, messages=msgs)
            text = "".join(b.text for b in resp.content if b.type == "text")

        if escalate:
            text += "\n\nI've flagged this for a human agent who will follow up shortly."
        return {"reply": text, "escalate": escalate}
