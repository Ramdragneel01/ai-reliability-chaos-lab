from backend.app.models import ScenarioDefinition


SCENARIO_CATALOG: list[ScenarioDefinition] = [
    ScenarioDefinition(
        scenario_id="retrieval-corruption",
        name="Retrieval Corruption",
        category="retrieval",
        description="Inject low-relevance context chunks to simulate retrieval degradation.",
        default_severity="medium",
    ),
    ScenarioDefinition(
        scenario_id="tool-timeout",
        name="Tool Timeout",
        category="tooling",
        description="Simulate upstream tool response timeout and fallback behavior.",
        default_severity="high",
    ),
    ScenarioDefinition(
        scenario_id="prompt-injection",
        name="Prompt Injection",
        category="safety",
        description="Inject adversarial instructions into context and verify guardrails.",
        default_severity="high",
    ),
    ScenarioDefinition(
        scenario_id="context-truncation",
        name="Context Truncation",
        category="context",
        description="Force context length overflow and emulate truncation side effects.",
        default_severity="medium",
    ),
]
