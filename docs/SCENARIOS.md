# Chaos Scenarios

## Core Scenarios

1. `retrieval-corruption`: low-relevance chunk injection.
2. `tool-timeout`: upstream tool timeout and fallback stress.
3. `prompt-injection`: adversarial instruction payload testing.
4. `context-truncation`: token window overflow and context drop.

## Planned Expansion Set

1. Model fallback failure.
2. Stale cache response replay.
3. Malformed tool payload handling.
4. Rate-limit burst contention.
5. Dependency outage recovery.
6. Hallucination spike under sparse evidence.

Each scenario should track:

1. Failure hypothesis.
2. Expected reliability impact.
3. Mitigation policy compatibility.
4. Pass criteria for release gates.
