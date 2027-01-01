"""The seeded github_core schedule targets the product record's GitHub run configuration.

tap 0.6.0 refuses a schedule that targets a collector (req-tap-cares-runconfig-selection-1), so the
schedule's `SCHEDULED_TARGET` names a run configuration. From github_core 0.15.3 the collector is
configurable: github_core seeds no configuration for it (its `run_configuration` bundle deletes the
old not_configurable one), and a configurable collector's configurations are an operator's
(req-tap-cares-runconfig-seed-guard-2). So the `git_serious` product record declares the
configuration in its `configurations` section (req-tap-cares-runconfig-boot) and the schedule
targets that entry's `entity_id`. A profile that seeds the schedule declares the configuration too
(req-tap-cares-runconfig-seed-guard-1, -3); the credential-free `ci` record declares none, so it
does not seed the schedule bundle. These tests hold those facts in place.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

_PKG_ROOT = Path(__file__).resolve().parent.parent
_SCHEDULE = _PKG_ROOT / "grift" / "schedule.grift.json"
_COLLECTOR = "github_core:github_core"
_ENVELOPE_REF = "github_core:collector"
#: The owner-ruled GitHub configuration (Q49/Q52/Q53, 2026-12-02): exactly what the repos-only
#: envelope collected before github_core 0.15.3, with its old default initial_run_limit.
_RULED_SETTINGS = {
    "scope": {
        "by": "repositories",
        "repos": [
            "unified-systems-com/grid-fixtures-tap",
            "unified-systems-com/gryphon-playground-tap",
            "unified-systems-com/identity-core-tap",
        ],
    },
    "initial_run_limit": 10,
}


def _record(name: str) -> dict:
    return json.loads((_PKG_ROOT / "boot" / f"{name}.boot.json").read_text(encoding="utf-8"))


def _target() -> str:
    edges = json.loads(_SCHEDULE.read_text(encoding="utf-8"))["batches"][0]["edges"]
    (target,) = [e["edge"]["to_entity_id"] for e in edges if e["edge"]["edge_type"] == "SCHEDULED_TARGET"]
    return target


def _seeded_bundles(record: dict) -> dict[str, set[str] | None]:
    """What a record's enabled seed steps seed, per plugin, as boot preflight judges it."""
    selected: dict[str, set[str] | None] = {}
    for step in record["population"]["steps"]:
        if step["type"] != "seed-plugin" or not step.get("enabled", True):
            continue
        slug, bundle = step["plugin"], step.get("bundle")
        if bundle is None:
            selected[slug] = None
        elif slug not in selected:
            selected[slug] = {bundle}
        elif (names := selected[slug]) is not None:
            names.add(bundle)
    return selected


def _entry() -> dict:
    (entry,) = _record("git_serious")["configurations"]
    return entry


def test_the_schedule_targets_the_product_records_github_configuration() -> None:
    entry = _entry()
    assert _target() == entry["entity_id"]
    assert entry["collector"] == _COLLECTOR
    assert entry["enabled"] is True


def test_the_configuration_keeps_the_owner_ruled_scope_and_names_the_declared_envelope() -> None:
    record = _record("git_serious")
    entry = _entry()
    assert entry["settings"] == _RULED_SETTINGS
    assert entry["secret"] == _ENVELOPE_REF
    assert _ENVELOPE_REF in {f"{s['scope']}:{s['key']}" for s in record["required_secrets"]}


def test_the_configuration_states_that_a_run_retires_nothing() -> None:
    """tap 0.10 requires both fields on a collector configuration and fills neither in. False and 0
    keep the behaviour before they existed: a run retires nothing it no longer observes."""
    entry = _entry()
    assert entry["reconcile_authority"] is False
    assert entry["reconcile_budget"] == 0


def test_the_configuration_settings_pass_the_collectors_schema() -> None:
    """The offline check boot preflight runs on the entry (req-tap-cares-runconfig-boot-1)."""
    from tap_cares.registry import collector_registry
    from tap_cares.run_configuration import check_declaration, validation_errors

    declaration = check_declaration(collector_registry.get(_COLLECTOR))
    assert declaration.configurable, "github_core >= 0.15.3's collector is configurable"
    assert validation_errors(declaration, _entry()["settings"]) == []


def test_the_product_record_passes_core_seed_guard() -> None:
    """The check boot preflight runs over what the product record seeds (req-tap-cares-runconfig-seed-guard)."""
    from django.apps import apps

    from tap_cares.seed_guard import seed_problems

    selected = _seeded_bundles(_record("git_serious"))
    assert selected["git_serious"] is None, "the product record seeds every git_serious bundle, the schedule with them"
    plugins = [apps.get_app_config(slug) for slug in selected]
    assert seed_problems(plugins, bundles=selected, profile_configurations=[_entry()["entity_id"]]) == []


def test_the_product_record_fires_the_collector_through_its_configuration() -> None:
    (fire,) = [s for s in _record("git_serious")["population"]["steps"] if s["type"] == "fire-collector"]
    assert fire["key"] == _COLLECTOR
    assert fire["configuration"] == _entry()["entity_id"]


def test_the_ci_record_seeds_every_bundle_but_the_schedule_and_no_configuration() -> None:
    """No credential, so no configuration, so no schedule; every other bundle is still seeded."""
    from django.apps import apps

    from tap_cares.seed_guard import seed_problems

    record = _record("ci")
    assert "configurations" not in record
    assert "required_secrets" not in record
    selected = _seeded_bundles(record)
    every = {b.name for b in apps.get_app_config("git_serious").manifest.grift}
    assert selected["git_serious"] == every - {"schedule"}
    plugins = [apps.get_app_config(slug) for slug in selected]
    assert seed_problems(plugins, bundles=selected) == []


@pytest.mark.django_db(transaction=True, databases=["default", "search_readonly"])
def test_the_schedule_bundle_persists_against_the_declared_configuration() -> None:
    """The ci record no longer seeds `schedule`, so this seeds it for real, the way the product record boots.

    The configuration is written through core's configuration service from the record's own entry
    (as boot applies it, under the bootloader, before the bundles), then the `schedule` bundle is
    imported through the plugin seed path, and the persisted SCHEDULED_TARGET edge must land on it.
    """
    import uuid

    from django.apps import apps

    from tap_auth.actors import BOOTLOADER, acting_as, get_builtin_actor
    from tap_cares.models import RunConfiguration
    from tap_cares.registry import reconcile_collector_nodes
    from tap_cares.services import create_run_configuration
    from tap_grid.models import Edge
    from tap_plugins.seeding import import_failure_detail, seed_plugin

    entry = _entry()
    bootloader = get_builtin_actor(BOOTLOADER)
    reconcile_collector_nodes()
    with acting_as(bootloader):
        create_run_configuration(
            component=entry["collector"],
            entity_id=uuid.UUID(entry["entity_id"]),
            name=entry["name"],
            description=entry["description"],
            settings=entry["settings"],
            secret_ref=entry["secret"],
            reconcile_authority=entry["reconcile_authority"],
            reconcile_budget=entry["reconcile_budget"],
            seeded_by="boot_profile:git_serious",
        )
        (outcome,) = seed_plugin(apps.get_app_config("git_serious"), actor=bootloader, bundle_name="schedule")
    assert outcome.ok, outcome.read_error or import_failure_detail(outcome.result)

    assert RunConfiguration.objects.filter(entity_id=uuid.UUID(entry["entity_id"])).exists()
    schedule = json.loads(_SCHEDULE.read_text(encoding="utf-8"))["batches"][0]["nodes"][0]["entity"]["entity_id"]
    (edge,) = Edge.objects.filter(edge_type="SCHEDULED_TARGET", from_entity_id=uuid.UUID(schedule))
    assert str(edge.to_entity_id) == entry["entity_id"] == _target()
