"""The behavior pack must depend on the resource pack version that actually ships."""
import json
import shutil

import pytest

import add_planet
import version

REAL = {
    "BP_MANIFEST": version.BP_MANIFEST,
    "RP_MANIFEST": version.RP_MANIFEST,
    "WORLD_BP_JSON": version.WORLD_BP_JSON,
    "WORLD_RP_JSON": version.WORLD_RP_JSON,
}


def dependency_and_rp_header(bp_path, rp_path):
    bp = json.loads(bp_path.read_text())
    rp = json.loads(rp_path.read_text())
    [dependency] = [d for d in bp["dependencies"] if "uuid" in d]
    return dependency, rp["header"]


@pytest.fixture
def packs(tmp_path, monkeypatch):
    """Copies of the pack files, so the real ones are never written."""
    copies = {}
    for name, source in REAL.items():
        copies[name] = tmp_path / f"{name}.json"
        shutil.copy(source, copies[name])
        for module in (version, add_planet):
            monkeypatch.setattr(module, name, copies[name], raising=False)
    return copies


def test_committed_dependency_matches_rp():
    dependency, rp = dependency_and_rp_header(REAL["BP_MANIFEST"], REAL["RP_MANIFEST"])
    assert dependency["uuid"] == rp["uuid"]
    assert dependency["version"] == rp["version"]


def test_bump_rp_version_updates_dependency(packs):
    add_planet.bump_rp_version()
    dependency, rp = dependency_and_rp_header(packs["BP_MANIFEST"], packs["RP_MANIFEST"])
    assert dependency["version"] == rp["version"]


def test_rotate_uuids_updates_dependency(packs):
    version.rotate_uuids([9, 9, 9])
    dependency, rp = dependency_and_rp_header(packs["BP_MANIFEST"], packs["RP_MANIFEST"])
    assert dependency["uuid"] == rp["uuid"]
    assert dependency["version"] == [9, 9, 9]
