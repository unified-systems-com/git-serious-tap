"""The seeded github_core schedule targets github_core's run configuration (tap 0.6).

tap 0.6.0 refuses a schedule that targets a collector (req-tap-cares-runconfig-selection-1): its
`SCHEDULED_TARGET` names the collector's one not_configurable run configuration, which github_core
seeds in its `run_configuration` bundle. A profile that seeds this schedule seeds that configuration
too, and boot does not pull it in (req-tap-cares-runconfig-seed-guard-3). Both shipped boot records
do, and these tests hold all three of those facts in place.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

_PKG_ROOT = Path(__file__).resolve().parent.parent
_SCHEDULE = _PKG_ROOT / "grift" / "schedule.grift.json"
_RECORDS = ("ci", "git_serious")
_COLLECTOR = "github_core:github_core"


def _github_core_bundle(name: str) -> dict:
    """One of github_core's GRIFT bundles, by its manifest name, from the installed release."""
    from django.apps import apps

    manifest = apps.get_app_config("github_core").manifest
    (bundle,) = [b for b in manifest.grift if b.name == name]
    return json.loads((manifest.plugin_root / bundle.path).read_text(encoding="utf-8"))


def _target() -> str:
    edges = json.loads(_SCHEDULE.read_text(encoding="utf-8"))["batches"][0]["edges"]
    (target,) = [e["edge"]["to_entity_id"] for e in edges if e["edge"]["edge_type"] == "SCHEDULED_TARGET"]
    return target


def test_the_schedule_targets_github_cores_collector_configuration() -> None:
    """The target is the configuration whose CONFIGURES edge names github_core's collector by natural key."""
    batch = _github_core_bundle("run_configuration")["batches"][0]
    nodes = {n["entity"]["entity_id"]: n for n in batch["nodes"]}
    target = _target()

    assert target in nodes, "SCHEDULED_TARGET must name a run configuration github_core seeds"
    assert nodes[target]["node"]["configurability"] == "not_configurable"
    (configures,) = [e for e in batch["edges"] if e["edge"]["from_entity_id"] == target]
    assert configures["edge"]["edge_type"] == "CONFIGURES"
    assert configures["edge"]["to_key"] == {"entity_type": "collector", "key": {"collector_registry": _COLLECTOR}}


def test_the_schedule_and_its_configuration_pass_core_seed_guard() -> None:
    """The check boot preflight runs over a profile that seeds both bundles (req-tap-cares-runconfig-seed-guard)."""
    from django.apps import apps

    from tap_cares.seed_guard import seed_problems

    plugins = [apps.get_app_config("github_core"), apps.get_app_config("git_serious")]
    assert seed_problems(plugins, bundles={"github_core": {"run_configuration"}, "git_serious": None}) == []


@pytest.mark.parametrize("record", _RECORDS)
def test_each_record_seeds_github_cores_run_configuration_first(record: str) -> None:
    """Every shipped profile that seeds git_serious seeds the configuration its schedule targets, first."""
    data = json.loads((_PKG_ROOT / "boot" / f"{record}.boot.json").read_text(encoding="utf-8"))
    steps = [s for s in data["population"]["steps"] if s.get("enabled", True)]

    assert any(s["type"] == "seed-plugin" and s["plugin"] == "git_serious" for s in steps)
    first = steps[0]
    assert (first["type"], first["plugin"], first.get("bundle")) == ("seed-plugin", "github_core", "run_configuration")
