from backend.app.engine import POLICY_EFFECTS, SCENARIO_PROFILES
from backend.app.policies import POLICY_CATALOG
from backend.app.scenario_catalog import SCENARIO_CATALOG


def test_every_catalog_scenario_has_an_engine_profile() -> None:
    catalog_ids = {scenario.scenario_id for scenario in SCENARIO_CATALOG}
    engine_ids = set(SCENARIO_PROFILES)
    missing_profiles = catalog_ids - engine_ids
    assert not missing_profiles, f"Catalog scenarios without an engine profile: {sorted(missing_profiles)}"


def test_every_engine_profile_is_documented_in_catalog() -> None:
    catalog_ids = {scenario.scenario_id for scenario in SCENARIO_CATALOG}
    engine_ids = set(SCENARIO_PROFILES)
    undocumented = engine_ids - catalog_ids
    assert not undocumented, f"Engine profiles missing a catalog entry: {sorted(undocumented)}"


def test_catalog_severity_matches_engine_profile_severity() -> None:
    for scenario in SCENARIO_CATALOG:
        profile = SCENARIO_PROFILES[scenario.scenario_id]
        assert scenario.default_severity == profile.severity, (
            f"Severity drift for {scenario.scenario_id}: "
            f"catalog={scenario.default_severity} engine={profile.severity}"
        )


def test_catalog_scenario_ids_are_unique() -> None:
    ids = [scenario.scenario_id for scenario in SCENARIO_CATALOG]
    assert len(ids) == len(set(ids)), "Duplicate scenario_id values found in SCENARIO_CATALOG"


def test_every_policy_catalog_entry_has_runtime_effects() -> None:
    catalog_modes = {policy.mode for policy in POLICY_CATALOG}
    effect_modes = set(POLICY_EFFECTS)
    assert catalog_modes == effect_modes, (
        f"Policy catalog and runtime effects diverge: "
        f"catalog={sorted(catalog_modes)} effects={sorted(effect_modes)}"
    )


def test_policy_catalog_modes_are_unique() -> None:
    modes = [policy.mode for policy in POLICY_CATALOG]
    assert len(modes) == len(set(modes)), "Duplicate policy mode values found in POLICY_CATALOG"
