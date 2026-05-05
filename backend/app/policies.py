from backend.app.models import PolicyDefinition


POLICY_CATALOG: list[PolicyDefinition] = [
    PolicyDefinition(
        mode="strict",
        goal="Maximize answer reliability and safety boundaries.",
        tradeoffs="Higher latency and cost under sustained load.",
    ),
    PolicyDefinition(
        mode="balanced",
        goal="Maintain strong reliability with moderate latency impact.",
        tradeoffs="Medium cost and moderate mitigation depth.",
    ),
    PolicyDefinition(
        mode="latency-first",
        goal="Protect user response time during partial outages.",
        tradeoffs="Lower reliability recovery and reduced guardrail strictness.",
    ),
]
