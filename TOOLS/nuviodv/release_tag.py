"""The tag of a native release: <mpv version of upstream>.<n>, like 0.42.0.15. The same file on every branch."""
import json
from pathlib import Path
import re
import subprocess

REPOSITORY = "Darkaxt/mpv"
# Dolby Vision releases up to nuviodv-windows-dv.14 are the first 14 of this count, on mpv 0.42.0.
PUBLISHED_BEFORE = {"0.42.0": 14}


def mpv_version():
    return (Path(__file__).parents[2] / "MPV_VERSION").read_text().strip().split("-")[0]


def published_tags(version):
    """Tags and releases of this mpv version, drafts included. All branches share one count."""
    def gh(*args):
        return json.loads(subprocess.run(["gh", *args], check=True, capture_output=True, text=True).stdout)
    refs = gh("api", f"repos/{REPOSITORY}/git/matching-refs/tags/{version}.")
    releases = gh("release", "list", "--repo", REPOSITORY, "--limit", "1000", "--json", "tagName")
    return {ref["ref"].removeprefix("refs/tags/") for ref in refs} | {item["tagName"] for item in releases}


def check(tag, version, published):
    form = re.compile(re.escape(version) + r"\.([1-9]\d*)")
    match = form.fullmatch(tag)
    if match is None:
        raise ValueError(f"Set the release in sources.json to {version}.<n> before the build, not {tag}")
    counts = [int(found[1]) for found in map(form.fullmatch, published) if found]
    highest = max([PUBLISHED_BEFORE.get(version, 0), *counts])
    if int(match[1]) <= highest:
        raise ValueError(f"{tag} is published already or below the count: the next free tag is {version}.{highest + 1}")
