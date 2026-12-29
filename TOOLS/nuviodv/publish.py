"""Publish only after Windows qualification has completed successfully. The same file on every branch."""
import json
from pathlib import Path
import subprocess
import sys

import release_tag

directory = Path(sys.argv[1])
lock = json.loads(Path(__file__).with_name("sources.json").read_text())
report = json.loads((directory / "verification-warp.json").read_text())
tag = lock["release"]
version = release_tag.mpv_version()
try:
    release_tag.check(tag, version, release_tag.published_tags(version))
except ValueError as error:
    sys.exit(str(error))

# The kind of build: its name in the title, whether it becomes Latest, and its notes.
KINDS = {
    "dolby-vision": ("Dolby Vision", True, f"""Owned Windows x64 Dolby Vision baseline from `{report['mpv_source']}`.

Built from Darkaxt/mpv with pinned FFmpeg and libplacebo, including the OpenGL
sync-object leak correction. Windows libmpv API and GPU-next SDR/Profile 5/Profile
8.1 rendering verified with software decoding and D3D11 WARP. Screenshots, runtime
logs, dependency lock, build evidence and checksums accompany the package.

This native baseline does not replace Nuvio's pinned enhancement DLL. The shipped
AnimeJaNai/SVP runtime is maintained separately. Native Dolby Vision display signaling, full Profile
7 FEL and long-playback compatibility are not certified by this smoke test.
"""),
    "animejanai": ("AnimeJaNai", False, f"""Owned Windows x64 AnimeJaNai-capable libmpv from `{report['mpv_source']}`.

Built from Darkaxt/mpv branch `nuviodv-animejanai` (the-database/mpv with the owned
NuvioDV tooling merged) with pinned OpenSSL, FFmpeg and libplacebo, the OpenGL
sync-object leak correction and the vendored Windows/NVIDIA Vulkan presentation
patches. Includes `vf=animejanai`, VapourSynth support and the optional GPL
`ajn-mvtools.dll`, and the WASAPI explicit audio-session and device-role options.
Windows libmpv API and GPU-next SDR/Profile 5/Profile 8.1 rendering verified with
software decoding and D3D11 WARP. Separate GNU debug files for the stripped DLLs are
in `nuviodv-windows-x64-symbols.zip` when that asset is present.

Qualification candidate only: not promoted into Nuvio. The AnimeJaNai inference
library, TensorRT runtime and models are not part of this package.
"""),
}
if lock["kind"] not in KINDS:
    sys.exit(f"Unknown kind of build in sources.json: {lock['kind']}")
name, latest, text = KINDS[lock["kind"]]
notes = directory / "release-notes.md"
notes.write_text(text)
files = [directory / "nuviodv-windows-x64.zip", directory / "SHA256SUMS",
         directory / "verification-warp.json"]
files += sorted(directory.glob("nuviodv-windows-x64-symbols.zip"))
files += sorted(directory.glob("warp-*.png")) + sorted(directory.glob("warp-*.log"))
subprocess.run(["gh", "release", "create", tag, "--repo", release_tag.REPOSITORY,
                "--target", report["mpv_source"], "--title", f"NuvioDV Windows libmpv, {name} — {tag}",
                "--notes-file", str(notes), f"--latest={str(latest).lower()}", *map(str, files)], check=True)
