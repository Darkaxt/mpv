# NuvioDV Windows Dolby Vision runtime

Authorization: the 2026-11-08 request to import Dolby Vision support into
`Darkaxt/mpv` and update its README, followed by the user's instruction to update
Android mpv for consumption by Nuvio. AnimeJaNai and SVP integration are separate
subsequent features. Windows app-runtime promotion remains outside this request;
Android library and NuvioMobileDV integration are now explicitly included.

## Requirements

- DV1: Build Windows x64 mpv and libmpv from this fork. Retain upstream history
  and reuse the upstream full MinGW build, with immutable build inputs.
- DV2: Retain FFmpeg's Dolby Vision RPU parsing and libplacebo's reshaping,
  tone mapping and GPU-next rendering. Pin the existing known-good FFmpeg
  `9a861e9687d30e657d59521817cad18405995983`. Current mpv requires libplacebo
  API 387, exceeding the old Windows pin's API 377, so use libplacebo
  `9fabf6d5057c40089afb020017c6347002b07308`. Verify ancestry of libplacebo
  sync-object leak fix `c93aa134ab62365ce1177efff99b8e1e66a818e7`.
- DV3: Verify the actual Windows library's public API and SDR / Dolby Vision
  Profile 5 / Profile 8 playback through GPU-next on Windows. Hardware display
  signaling, full Profile 7 FEL reconstruction and long-playback compatibility
  are not established by these short native tests and must not be claimed.
- DV4: Publish a normal native release with DLL, CLI, public headers/import
  library, licenses, exact source/dependency manifest, checksums and build/test
  evidence. Independently retrieve the published package and verify its hash,
  contents and DLL API. Preserve the installed Nuvio runtime's existing pin;
  this request does not implement the next feature or promote a Windows app
  runtime. Android application delivery follows DV6-DV7 below.
- DV5: Explain the Windows/Android difference and actual capabilities in README.
  Windows uses FFmpeg/libplacebo; it does not need the Android wrapper or a
  separately linked libdovi. Keep the three-day native maintenance coverage.
- DV6 (added by direct user steering): Update the Android native mpv revision,
  reconcile the dependencies and carried Dolby Vision patches required by that
  revision, and verify the ARM64 release AAR under the Android library's
  `docs/NUVIO_LIBRARY_FORK_SPEC.md`. Preserve the 0.1.12 wrapper API, independent
  libplacebo leak correction and unrelated dependency pins where compatible.
- DV7: Consume that exact verified AAR in NuvioMobileDV, update runtime provenance
  and fork version/code, pass the mobile maintenance specification's required
  contracts/Android checks, and deliver a normal signed Android release. Verify
  the published APK and native payload. Do not silently claim device playback
  validation or access an Android endpoint without its managed workflow.

## Release tag

From the build after nuviodv-windows-dv.14 on, the tag is `<mpv version of upstream>.<n>`: the
numbers in `MPV_VERSION` and our count, without a word or a leading `v`. The next one is 0.42.0.15.
`<n>` goes up by one with every release, has no upper limit, and restarts at 1 when upstream's mpv
version changes. The Dolby Vision builds (branch master) and the AnimeJaNai builds (branch
nuviodv-animejanai, up to nuviodv-windows-ajn.3) share this count. Set the tag as `release` in
`TOOLS/nuviodv/sources.json` before the build, because the package manifest records it; `kind` there says
which build it is and decides the title, the notes and whether the release becomes Latest. `publish.py` refuses
any other form, a tag that exists, and a number not above the published ones. `publish.py`,
`release_tag.py` and `test_publish.py` are the same on both branches; change them together. Published tags and the
applications' pins stay as they are.

## Execution and reconciliation

### 2026-12-27 upstream watch

Authority: the Claude-owned Reframe watch nuviodv-mpv-upstream. Canonical
D:\Projects\mpv stays on nuviodv-animejanai; master is maintained in disposable
worktree D:\Temp\nuviodv-mpv-sync-5338090, removed after the push.

Earlier merges a8c08037d4 (manual typo) and 20cd0c529d (Wayland only) took no
rebuild. This conflict-free normal merge takes seven upstream commits through
5338090dfa. filters/f_swresample.c/.h: the default resampling filter is 32 taps
(maximum 256), linear interpolation is on, and 8/16 bit audio is resampled in
floating point. video/out/gpu_next/video.c: overlays use the color space of the
rendered frame, including Dolby Vision, and are updated after the frame queue. The
rest is CI and the manual. The fork carries no changes of its own in these files.
No meson, dependency or owned build change; every pin, the image digest and
libplacebo c93aa134 are retained. Only the native release counter advances to
nuviodv-windows-dv.14. App DLL pins unchanged.

Required acceptance: the complete pinned hosted build and native contracts,
actual Windows API and GPU-next SDR/P5/P8.1 qualification, normal publication,
and independent artifact/hash/source/lock/license checks.

Qualification is verified: original run 52130335017 succeeds on the first attempt
(build and Windows jobs) with actual Windows WARP GPU-next SDR/P5/P8.1 (both DV
profiles detected, dolbyvision matrix). Normal nuviodv-windows-dv.14 targets exact
source ca5103db769dcbd1360788e53a19d348c25a437c. Independently retrieved ZIP SHA-256
c223df0061126fabe457d2ea5d8788fc23c9f7752e4d7de3fa7186c6854effb6 matches SHA256SUMS
and GitHub's asset digest; DLL aac45e1c437ddea0a0a92669e370cdbf69e70a015d3c5b7f73032d5fe9cac55d
matches the verification report (client API 131079 / 2.7). Manifest keeps the image
digest and libplacebo c93aa134; dependency licenses are present; the three
screenshot hashes match and the inspected P8.1 frame is a correctly mapped furnace
frame. No hardware HDR signaling, FEL or long-playback certification is claimed.
App DLL pins are not promoted.

### 2026-12-21 upstream watch

Authority: the Claude-owned Reframe watch nuviodv-mpv-upstream. Canonical
D:\Projects\mpv stays on nuviodv-animejanai; master is maintained in disposable
worktree D:\Temp
uviodv-mpv-sync-af4a2cd, removed after the push.

Earlier merges 2b6bc09317 and 83dfa3420b took CI-only upstream commits (through
489823608d) without a rebuild. This conflict-free normal merge takes six upstream
commits through af4a2cd749 (video/out/gpu_next/video.c, DOCS/man/options.rst):
GPU-next respects --use-embedded-icc-profile, takes the source color space from an
embedded ICC profile and keeps its sRGB curve, and preserves sRGB shadows with sRGB
display profiles. The fork carries no changes of its own in these files. No meson,
dependency or owned build change; every pin, the image digest and libplacebo
c93aa134 are retained. Only the native release counter advances to
nuviodv-windows-dv.13. App DLL pins unchanged.

Required acceptance: the complete pinned hosted build and native contracts,
actual Windows API and GPU-next SDR/P5/P8.1 qualification, normal publication,
and independent artifact/hash/source/lock/license checks.

Qualification is verified: original run 50773582730 succeeds on the first attempt
(build and Windows jobs) with actual Windows WARP GPU-next SDR/P5/P8.1 (both DV
profiles detected, dolbyvision matrix). Normal nuviodv-windows-dv.13 targets exact
source b7cb8c894cd0d34cfe5f42fb55feff2b0c8e18d0. Independently retrieved ZIP SHA-256
8052ae28185d8e68499d8024b7557cb7a5044544c6c76fd2de45a7cbb1bb4629 matches SHA256SUMS
and GitHub's asset digest; DLL 1be7d8596239392e2cb08e826261f88fee75ead937bc2db7a3374757040c448c
matches the verification report (client API 131079 / 2.7). Manifest keeps the image
digest and libplacebo c93aa134; dependency licenses are present; the three
screenshot hashes match and the inspected P8.1 frame is a correctly mapped furnace
frame. No hardware HDR signaling, FEL or long-playback certification is claimed.
App DLL pins are not promoted.

### 2026-12-16 upstream watch

Authority: the Claude-owned Reframe watch nuviodv-mpv-upstream. Canonical
D:\Projects\mpv stays on nuviodv-animejanai; master is maintained in disposable
worktree D:\Temp\nuviodv-mpv-sync-af46702, removed after the push.

This conflict-free normal merge takes seven upstream commits through af46702b05
(player/command.c, video/out/gpu/video.[ch], video/out/gpu_next/video.c,
video/out/vo.h, docs): GPU-next --interpolation=motion with its motion-estimation
options and vo-passes reporting, the performance-data pass limit raised to 128,
and unknown render stages no longer aborting. The motion code is compiled only
for libplacebo API >= 418 (one stage name for >= 391); the pinned libplacebo
9fabf6d5 provides API 387, so motion interpolation is not available in this
build and the pin is deliberately kept (no request to raise it). The fork carries
no changes of its own in these files. No meson, dependency or owned build change;
every pin, the image digest and libplacebo c93aa134 are retained. Only the native
release counter advances to nuviodv-windows-dv.12. App DLL pins unchanged.

Required acceptance: the complete pinned hosted build and native contracts,
actual Windows API and GPU-next SDR/P5/P8.1 qualification, normal publication,
and independent artifact/hash/source/lock/license checks.

A first push carried CRLF line endings in this spec and TOOLS/nuviodv/sources.json;
6753266edb restored LF (content unchanged) before the build.

Qualification is verified: original run 49884208200 succeeds on the first attempt
(build and Windows jobs) with actual Windows WARP GPU-next SDR/P5/P8.1 (both DV
profiles detected, dolbyvision matrix). Normal nuviodv-windows-dv.12 targets exact
source 6753266edb1570f8554081d3298246011516047a. Independently retrieved ZIP SHA-256
b94eefac954bd6adf2092243b67da52cbdab43db45b72a9b5c64eb8018e7e793 matches SHA256SUMS
and GitHub's asset digest; DLL f4abf52fb5afa0bea671c4e337cab83c3e5bf6efbe30981ce4dccf8e64b93c24
matches the verification report (client API 131079 / 2.7). Manifest keeps the image
digest, FFmpeg/libplacebo pins and c93aa134; dependency licenses, CLI, headers and
import library are present; the three screenshot hashes match and the inspected
frames are a valid SDR gradient and correctly mapped furnace frames for both DV
profiles. No hardware HDR signaling, FEL or long-playback certification is claimed.
App DLL pins are not promoted.

### 2026-12-15 upstream watch

Authority: the Claude-owned Reframe watch nuviodv-mpv-upstream. Canonical
D:\Projects\mpv stays on nuviodv-animejanai; master is maintained in disposable
worktree D:\Temp\nuviodv-mpv-sync-9880c3f, removed after the push.

This conflict-free normal merge takes 9880c3f7a5 (video/out/gpu_next/context.c,
vo_gpu_next.c): with an OpenGL context, GPU-next now presents through
pl_swapchain_swap_buffers, so --swapchain-depth takes effect and the per-frame
fence no longer leaks (#15099). Other GPU APIs keep the same swap call. The fork
carries no changes of its own in these files. No meson, dependency or owned build
change; every pin, the image digest and libplacebo c93aa134 are retained. Only the
native release counter advances to nuviodv-windows-dv.11. App DLL pins unchanged.

Required acceptance: the complete pinned hosted build and native contracts,
actual Windows API and GPU-next SDR/P5/P8.1 qualification, normal publication,
and independent artifact/hash/source/lock/license checks.

Qualification is verified: original run 49627019432 succeeds on the first attempt
(build and Windows jobs) with actual Windows WARP GPU-next SDR/P5/P8.1 (both DV
profiles detected, dolbyvision matrix). Normal nuviodv-windows-dv.11 targets exact
source 7deddac6a83912ff9b8bef6a3aeeef97f8d417c4. Independently retrieved ZIP SHA-256
fb7e88f8c32e1514526786571c39df200fa0c916237e711726194179631ec3ff matches SHA256SUMS
and GitHub's asset digest; DLL d64f2927777a40b066cc5037e38548023cdfec6cc99be1806810b8a4ae08af1d
matches the verification report (client API 131079 / 2.7). Manifest keeps the image
digest and libplacebo c93aa134; dependency licenses, headers and import library are
present; the three screenshot hashes match and the inspected frames are a valid SDR
gradient and a correctly mapped furnace frame. No hardware HDR signaling, FEL or
long-playback certification is claimed. App DLL pins are not promoted.

### 2026-12-14 upstream watch

Authority: the Claude-owned Reframe watch nuviodv-mpv-upstream. Canonical
D:\Projects\mpv stays on nuviodv-animejanai; master is maintained in disposable
worktree D:\Temp\nuviodv-mpv-sync-412645e, removed after the push.

Earlier on 2026-12-14, 60be05fe34 merged five macOS CI-only upstream commits
through 075e1ff437 without a rebuild. This conflict-free normal merge takes
412645e6e2 (sub/packer.c): packaged subtitle images come from an image pool
instead of being copied on every frame when the VO is late. The fork carries no
changes of its own in sub/packer.c. No meson, dependency or owned build change;
every pin, the image digest and libplacebo c93aa134 are retained. Only the native
release counter advances to nuviodv-windows-dv.10. App DLL pins unchanged.

Required acceptance: the complete pinned hosted build and native contracts,
actual Windows API and GPU-next SDR/P5/P8.1 qualification, normal publication,
and independent artifact/hash/source/lock/license checks.

Qualification is verified: original run 49409253891 succeeds on the first attempt
(build and Windows jobs), with 16/0 native tests and actual Windows WARP GPU-next
SDR/P5/P8.1 (both DV profiles detected, dolbyvision matrix). Normal
nuviodv-windows-dv.10 targets exact source 7357abe750aba05e87558a663e94561f6d55af4f.
Independently retrieved ZIP SHA-256
0f132bd66cfd3f34d25c05593738f7ac5fb69f8e7da73ea4372b90310a119724 matches SHA256SUMS
and GitHub's asset digest; DLL adb38b75a84aa709c92eaa636427263a6a8847b192026f412a0774ccd437f032
matches the verification report (client API 131079 / 2.7). Manifest keeps the image
digest, FFmpeg/libplacebo pins and c93aa134; dependency licenses, CLI, headers and
import library are present; the three screenshot hashes match and the inspected
frames are a valid SDR gradient and correctly mapped furnace frames for both DV
profiles. No hardware HDR signaling, FEL or long-playback certification is claimed.
App DLL pins are not promoted.

### 2026-12-12 upstream watch

Authority: the Claude-owned Reframe watch nuviodv-mpv-upstream. Canonical
D:\Projects\mpv stays on nuviodv-animejanai; master is maintained in disposable
worktree D:\Temp\mpv-sync-55de5f1, removed after the push.

Conflict-free normal merge of two upstream commits through 55de5f1627
(8093e94f5a, 55de5f1627): chmap_avchannel converts custom-order AVChannelLayouts
to channel maps and describes maps not in native order with a custom order
(audio/aframe.c, audio/chmap_avchannel.c/.h, filters/f_lavfi.c, test/chmap.c).
The fork carries no changes of its own in these files. No meson, dependency or
owned build change; every pin, the image digest and libplacebo c93aa134 are
retained. Only the native release counter advances to nuviodv-windows-dv.9. App
DLL pins unchanged.

Required acceptance: the complete pinned hosted build and native contracts,
actual Windows API and GPU-next SDR/P5/P8.1 qualification, normal publication,
and independent artifact/hash/source/lock/license checks.

Qualification is verified: original run 48905599480 succeeds on the first attempt
(build and Windows jobs), with 16/0 native tests and actual Windows WARP GPU-next
SDR/P5/P8.1 (both DV profiles detected, dolbyvision matrix). Normal
nuviodv-windows-dv.9 targets exact source 380595a778ca8b1fab23cc30bc9c8aab3e0669f9.
Independently retrieved ZIP SHA-256
15bdd9f817706e87e5fb88845959a754b7b810ec55173481221f5a0ca2a45e23 matches SHA256SUMS
and GitHub's asset digest; DLL b08f7082c85aea29d22dab8604a70e2e10433b8c6d4310db7a86f49f2d69fc88
matches the verification report (client API 131079 / 2.7). Manifest and sources keep
the image digest, FFmpeg/libplacebo pins and c93aa134; dependency licenses, CLI,
headers and import library are present; the three screenshot hashes match and the
inspected frames are a valid SDR gradient and correctly mapped furnace frames for
both DV profiles. No hardware HDR signaling, FEL or long-playback certification is
claimed. App DLL pins are not promoted.

### 2026-12-11 upstream watch

Authority: the Claude-owned Reframe watch nuviodv-mpv-upstream. Canonical
D:\Projects\mpv stays on nuviodv-animejanai; master is maintained in disposable
worktree D:\Temp\mpv-sync-2973caf, removed after the push.

Conflict-free normal merge of three upstream commits through 2973cafcd2:
mp_pts_unround() in common, vo_gpu_next queueing frames at un-rounded timestamps,
and vo_gpu_next no longer holding the DR lock while destroying a buffer (OpenGL
VO deadlock). The fork carries no changes of its own in common/common.h,
player/video.c or video/out/gpu_next/video.c. No meson, dependency or owned build
change; every pin, the image digest and libplacebo c93aa134 are retained. Only the
native release counter advances to nuviodv-windows-dv.8. App DLL pins unchanged.

Required acceptance: the complete pinned hosted build and native contracts,
actual Windows API and GPU-next SDR/P5/P8.1 qualification, normal publication,
and independent artifact/hash/source/lock/license checks.

Qualification is verified: original run 48878941436 succeeds on the first attempt
(build and Windows jobs), with 16/0 native tests and actual Windows WARP GPU-next
SDR/P5/P8.1 (both DV profiles detected, dolbyvision matrix). Normal
nuviodv-windows-dv.8 targets exact source c8cef73e2f8254ef7c235c6c808220eafb38ecac.
Independently retrieved ZIP SHA-256
6d6a82204f3f3d01181c253c8d07cd83d59cd996c82e29611abdc0684ce70eba matches SHA256SUMS
and GitHub's asset digest; DLL 25dd49725902209ea4527d9e599748e0503a3aef6735e4d489a15a6fff188687
matches the verification report (client API 131079 / 2.7). Manifest and sources keep
the image digest, FFmpeg/libplacebo pins and c93aa134; dependency licenses, CLI,
headers and import library are present; the three screenshot hashes match and the
inspected frames are a valid SDR gradient and correctly mapped furnace frames for
both DV profiles. No hardware HDR signaling, FEL or long-playback certification is
claimed. App DLL pins are not promoted.

### 2026-12-06 upstream watch

Authority: the Claude-owned Reframe watch nuviodv-mpv-upstream (replaced the
3-day heartbeat on 2026-12-04). Canonical D:\Projects\mpv stays on
nuviodv-animejanai; master is maintained in disposable worktree
D:\Temp\nuviodv-mpv-1206, removed through transactional-cleanup after the push.

Conflict-free normal merge of seven upstream commits through inspected
2a106158fb: demux_mkv zlib content-encoding buffer reuse/geometric growth, and a
Vulkan context/hwdec_vulkan refactor (mpvk_ctx lookup through the ra, no required
pl_vk_inst, extra queue families). No meson, dependency-minimum or owned
cross-build change; the Windows app renders through D3D11 GPU-next, but these
sources are compiled into libmpv, so the full pinned build and qualification are
required. No compatibility reason to change the pinned image, FFmpeg,
libplacebo/c93aa134 or any dependency. Only the native release counter advances
to nuviodv-windows-dv.7. App DLL/MVTools/AAR pins are unchanged.

Required acceptance: the complete pinned hosted build and native contracts,
actual Windows API and GPU-next SDR/P5/P8.1 qualification, normal publication,
and independent artifact/hash/source/lock/license checks.

Qualification is verified: original run 47637180426 succeeds on the first attempt
(build and Windows jobs), with 16/0 native tests (1 skip) and actual Windows WARP
GPU-next SDR/P5/P8.1 (both DV profiles detected, dolbyvision matrix). Normal
nuviodv-windows-dv.7 targets exact source caa465700a377dddd4f9d812930484fabfbc9482.
Independently retrieved ZIP SHA-256
778a552c0f44e03deea86da05fd916c713a1c55a190163f8a3c6efe37ca093c8 matches SHA256SUMS;
DLL 453a553be0c9778378371248bb3b1b32c61f1a884a06741792fd80a88b81c7c5 matches the
verification report (client API 131079 / 2.7). Manifest and sources keep
libplacebo c93aa134; dependency licenses, CLI, headers and import library are
present; the three screenshot hashes match and the inspected frames are a valid
SDR gradient and correctly mapped furnace frames for both DV profiles. No hardware
HDR signaling, FEL or long-playback certification is claimed. App DLL pins are not
promoted.

### 2026-11-25 recurring maintenance

Authority: the Claude-owned NuvioDV maintenance task (taken over from Codex on
2026-11-22). Canonical D:\Projects\mpv stays clean on nuviodv-animejanai /
814006b7fa. Master is maintained in disposable worktree
D:\Temp
uviodv-maint-1125-mpv-master (Git small-file I/O exception), removed
through transactional-cleanup after the push.

Conflict-free normal merge contains all 38 upstream commits through inspected
d32c910be6. Material changes: a libmpv gpu-next render backend with renderer
selection (MPV_RENDER_PARAM_RENDERER; render API now defaults to gpu-next),
client API 2.6 -> 2.7 (additive), vo_gpu_next queued-frame/subtitle/screenshot
fixes, the csputils target-gamut=auto BT.709 fix and upstream's win32 libaom pin.
The NuvioDV Windows app embeds through a window handle, not the render API, so
the default-renderer change does not alter Windows app behaviour. Meson adds only
the new gpu-next libmpv source and macOS sources; no dependency minimum or owned
cross-build script changed. No compatibility reason to change the pinned image,
FFmpeg, libplacebo/c93aa134 or any other dependency. Only the native release
counter advances to nuviodv-windows-dv.6. App DLL/MVTools/AAR pins are unchanged.

Required acceptance: the complete pinned hosted build and native contracts,
actual Windows API and GPU-next SDR/P5/P8.1 qualification, normal publication,
and independent artifact/hash/source/lock/license checks.

Qualification is verified: original run 45592148860 succeeds on the first attempt
(build and Windows jobs), with 16/0 native tests and actual Windows WARP GPU-next
SDR/P5/P8.1 (both DV profiles detected). Normal nuviodv-windows-dv.6 targets exact
source 3eb49ff4bb281972d59177d97a42110c3687ec87. Independently retrieved ZIP SHA-256
7c97c36a6022bdca9430b25b9c85ff105ea768d20def06fdaafc7347eb56b8be matches SHA256SUMS;
DLL 82b31152ddacf66986d288089ff2308e837584e17df8d826fc848c70aceaa671 matches the
verification report and loads in an isolated Windows process with client API
131079 / 2.7 (create/initialize/destroy pass). The manifest keeps the pinned image
digest and libplacebo c93aa134 fix; dependency licenses, CLI, headers and import
library are present. No hardware HDR signaling, FEL or long-playback certification
is claimed. App DLL pins are not promoted.

### 2026-11-20 recurring maintenance

Authority: existing four-fork maintenance heartbeat. Canonical feature checkout
D:\Projects\mpv stays clean on nuviodv-animejanai / 814006b7fa. Independent master
maintenance uses D:\Temp\nuviodv-maintenance-20261120-mpv-master (Git/native small-file
I/O exception), baseline inventory ebb6bcdc96b2c4055eb1fb8cbe069ff2. Final clean
pushed worktree/private registration must be removed immediately using a fresh
disposable-repository proof; shared refs/objects and the feature branch survive.

Conflict-free normal merge contains all 90 upstream commits through inspected
d11ffba253def00b5172c4b8b47e6b2eb765cae1. Preserve WASAPI patch 162b1ce46c.
Changes include Windows window-state/DWM fixes, presentation timing/AV sync,
GPU-next OpenGL direct rendering, stats and a bluray bounds correction. Meson
adds only the PR_SET_TIMERSLACK feature probe; no dependency minimum or owned
cross-build script changed. No compatibility reason to change the pinned image,
FFmpeg, libplacebo/c93aa134 or any other dependency. Only native release counter
advances to nuviodv-windows-dv.5. App DLL/MVTools/AAR pins and P7 history remain
unchanged; no enhancement feature is added or automatically merged.

Source is integrated and ready for validation, not yet qualified: exact full
pinned hosted build/native contracts, actual Windows API and GPU-next SDR/P5/P8.1,
normal publication and independent artifact/hash/source/lock/license/build/frame
and API checks remain required. No local WSL or Gradle build is needed. Retain the
original workflow identity to actual completion, without duplicate dispatch.
Material evidence is also recorded in Desktop docs/WINDOWS_PLAYBACK_ENHANCEMENTS_SPEC.md.

Qualification is verified: original run 44831823224 succeeds on the first attempt,
full pinned build/native tests and actual Windows D3D11/WARP GPU-next SDR/P5/P8.1.
Normal nuviodv-windows-dv.5 targets exact binary/verifier source
556759ef6e7e7cade8017d3a9501aecbc8de1542. Independently retrieved ZIP SHA-256
d44c0a66230b266c28c4d3b90067fac31822ec52b2be713c540f12983039f0c2; DLL
d8b1c1438cc44eff8ed9ff12f8d8ab044dd1b450dde5e2788182f7097ad9fdf2 independently
loads in an isolated Windows process with client API 131078 / 2.6. All nine public
asset digests, ZIP checksum, exact lock, ten dependency-license directories,
CLI/headers/import library, zero-failure native test log, build/compiler evidence
and all three runtime cases/PNG hashes pass. Inspected rendered images are a valid
SDR gradient and correctly mapped orange furnace frames for both DV profiles.
No hardware HDR signaling, FEL or long-playback certification is claimed.
Native API scratch is disposable D:\Temp\nuviodv-maintenance-20261120-native-api;
its probe process has exited and reviewed cleanup transaction
0d45c034952c75a38fbf8b58e9c9d44f removes the exact two spent members immediately.
Final source/evidence commit is retained on master before disposable-worktree
cleanup; its actual receipt is recorded in Desktop's maintenance ledger.

### 2026-11-17 recurring maintenance

The November 17 cross-repository ledger is Desktop `NUVIODESKTOP_PARITY_SPEC.md`.
Android normal `v1.1.0-nuviodv.1` and Desktop normal `0.1.37-nuviodv.1` are delivered
and independently verified; the latter is installed as MSI 1.1.3701. Their native
pins and shipped Anime4K / AnimeJaNai / SVP behavior remain required invariants.
The Android wrapper remains unchanged and healthy; do not rebuild its AAR.

Canonical `D:\Projects\mpv` stays clean on `nuviodv-animejanai` at
`814006b7fa3776cfe8500633f28294653a675aad`. Master is maintained only in owned
detached worktree `D:\Temp\nuviodv-maintenance-20261117-mpv-master`, using D: for
Git/native-source small-file I/O. Cleanup transaction
`5694ed2435bad17ac3018b549c43ed8e` records that exact path before creation. Once its
final clean HEAD is pushed and retained, add the disposable linked-worktree proof,
review both worktree/private administrative roots and remove them immediately
through the installed helper. Shared Git state and the feature checkout survive.

The conflict-free normal merge includes 57 commits through inspected upstream
`f92afa75cdb06e077a9ecd9a9ec2eb36b16327c2`, including GPU-next renderer/context
refactoring and Windows association changes. Preserve WASAPI patch `162b1ce46c`.
Meson adds the split renderer source without raising dependency minima. Changes
to tarball versions in `ci/build-mingw64.sh` do not affect this owned workflow,
which uses `ci/build-mingw64-full.sh` and the exact existing container/dependency
lock. No compatibility reason justifies changing those pins; retain every one,
including libplacebo `9fabf6d5` / `c93aa134` ancestry. Only candidate release counter
advances to `nuviodv-windows-dv.4`.

Required acceptance remains the complete pinned native build/contracts, actual
Windows DLL API and GPU-next SDR/Profile 5/Profile 8.1 qualification, normal
publication, and independent source/lock/license/hash/build/runtime evidence
checks. Reuse the original workflow identity after dispatch; no duplicate build.
Application DLL/AAR pins and the shipped P7 feature runtime are not promoted or
merged by this baseline work. No new enhancement acceptance is claimed.

Original run `44197733666` successfully builds exact native source
`7e14bd6985283420edf8aa872edf0dd412de912e` and passes native contracts. Windows
qualification then fails before playback at fixture retrieval: raw.githubusercontent
returns HTTP 429. No native release is published. The bounded repair uses
Chromium's canonical Gitiles tree at the same immutable Chromium commit, decodes
its documented base64 Git blob, checks the existing SHA-256 before writing, and
records the verification-source commit / fixture origin in the runtime report.
The real canonical-host retrieval passes for both unchanged fixtures (4537752 and
3528195 bytes, exact original hashes). No retry loop, new dependency pin or reduced
runtime criterion is introduced. Reuse original build artifact `44197733666` with
the existing `artifact_run` input for Windows requalification; the binary remains
source `7e14bd6985`, while the report identifies the corrected verifier separately.
No duplicate native compilation is required for this network-only verifier change.

Qualification and public native delivery pass. Requalification run `44200966496`
attempt 1 encountered HTTP 504 from Chromium's gateway, again before playback.
The supported failed-job rerun on the same identity (attempt 2) succeeds; its build
job is skipped and it consumes exact original artifact `44197733666`. All real
Windows GPU-next SDR/Profile 5/Profile 8.1 checks pass, followed by normal
`nuviodv-windows-dv.4` publication at binary source `7e14bd6985`. Runtime evidence
explicitly identifies verifier source `22ff2fd7b752257e935767205793ea2dbd8f8475`
and the immutable canonical Chromium fixture origin.

Independent public retrieval verifies tag/source/normal state and every GitHub
asset digest. ZIP SHA-256
`55e88ac1b36c2af8a5f3477b32c519f42fc7764592d8253a0248db9e2a25c570` also matches
SHA256SUMS. The exact source/dependency manifest, unchanged lock, licenses, public
headers/import library, CLI, build configuration and test evidence pass. Native
contracts report zero failures and the existing single Wine-only skip. The public
DLL SHA-256 `0fc5a186fb8648eda2226d29d1137fc9e4f27fe304c88884632ca202fb3a27bd`
independently loads API 2.6 on Windows. SDR and both DV rendered frames are visibly
valid and match report hashes. This is short WARP/D3D11 qualification, without
claims about physical HDR signaling or long-playback certification.

After the isolated loader process exits, its exact D: extraction is removed via
reviewed transaction `ce45d5eba8ba0e78a7f0bb0774ca926d` (2 members / 161487872 bytes,
zero exclusions/residuals). The cross-repository Desktop ledger records final
worktree/private-registration cleanup after this evidence commit is pushed. That
ledger is authoritative for maintenance-stage execution status. Both application
native pins and canonical feature checkout remain unchanged.

### 2026-11-14 recurring maintenance

The current cross-repository stage ledger is the November 14 section of
`C:\Users\darka\Documents\Projects\Desktop\NuvioDesktop\NUVIODESKTOP_PARITY_SPEC.md`.
Desktop delivery is COMPLETE: normal `0.1.36-nuviodv.1`, run `43649060098`, source
`a73c18937`; independent public MSI and installed/configuration/profile checks pass.
Android origin is zero behind inspected upstream `ba149964c`, with successful daily
sync/release `.7`; its local checkout was cleanly fast-forwarded. Android wrapper
`27bde9f7` remains zero behind FortunasXP with healthy AAR run `42532012258`.
Do not rebuild unchanged Android artifacts or change application native pins.

Native qualification and delivery are COMPLETE. Canonical `D:\Projects\mpv` remains untouched on
`nuviodv-animejanai` at `814006b7fa`; its already shipped feature runtime is
preserved. An exact disposable detached-master worktree at
`D:\Temp\nuviodv-maintenance-20261114-mpv-master` isolates this maintenance from
that binding. D: is used for Git/native-source small-file I/O; remove the worktree
through the installed disposable-repository cleanup contract once its final
source commit is pushed and retained by origin/master and no consumer remains.

The normal merge contains inspected upstream `bb4823e5f0` (six commits) and keeps
the remote master's WASAPI session/default-device-role patch `162b1ce46c`.
The Windows timer change requires native runtime verification. No dependency
minimum changed; retain every immutable image/dependency pin and libplacebo
`c93aa134` ancestry. Advance only the native baseline counter to
`nuviodv-windows-dv.3`. Run `43650453489` completed the pinned build and actual
Windows GPU-next SDR/Profile 5/Profile 8.1 checks, then published the normal native
release from `436e1f060ab471a231ec246edd648de7e0c7da4f`. Independently retrieved
ZIP SHA-256 `2d18f5a13d58570a5118620615190d4af8bec23d68627b60e3e93fed1090a478`
matches GitHub's asset digest and SHA256SUMS. Exact source/dependency lock, licenses,
headers/import library, CLI and build evidence pass inspection. Native contracts
report 16 passed, zero failed and one Wine-only skip; actual Windows qualification
covers the delivered DLL separately. The DLL SHA-256 is
`5a0113967b118ca640bd5f8aa783913f0b8917f9a0b18431e920b7b0fb553f71`;
independent Windows loading confirms API 2.6. Both DV screenshots show valid mapped
frames and their hashes match the report. This is short WARP/D3D11 qualification,
not physical HDR signaling or long-playback certification. The exact temporary
DLL extraction was removed immediately after loader exit through reviewed
transaction `66bc2b600b406051dfaa759240d68e5e` (2 members / 161484800 bytes).
No local WSL/Gradle/native build was needed for this stage.
Application DLL/AAR promotion and new enhancement features remain outside scope.

The November 11 Desktop blocker recorded below is historical: it was recovered
on November 12, and its application delivery is superseded by the verified
November 14 installation. The old phantom run is not an active native build.

### 2026-11-11 scheduled maintenance

Authorization: the recurring three-day maintenance instruction covers Android,
Desktop, Windows native mpv and the Android library, with normal releases and
independent artifact verification. Inspected upstream tips: Android `4135f96cd`,
Desktop `37ce07d35`, native mpv `bcde6b93cc`. All four checkouts were clean.
Android library has zero missing upstream commits and successful AAR run
`42532012258`; its existing qualified pin is retained without rebuilding.

| Maintenance stage | Status | Required acceptance / remaining work |
| --- | --- | --- |
| Android sync and normal delivery | COMPLETE | Source `e261d52ac` contains inspected upstream `4135f96cd`. Normal release `v0.6.12-nuviodv.1` / `12261` passes full Linux tests, signed build and authentication checks in run `43089796486`. Independent public APK SHA-256 `0ca27acd37c6d9eaceb83cd58956946b437ec34b244e2fa9e216c4de08179f8e`, signer/identity/updater and all ten pinned native libraries pass. Sync `43084002957` attempt 2 is a verified no-op. Mobile specification records complete failure/correction evidence; no test shadows or download production changes remain. |
| Desktop sync, Windows release and local upgrade | BLOCKED | Source `868730fb1736b184768a02952667a6514ad93701` integrates inspected upstream; full local tests/MSI and fork contracts passed. External GitHub orchestration inconsistency after incident `dvy0t3mvh1lg`: original run `43096139223` reports queued / attempt 1 with zero jobs, attempt 1 independently reports completed / startup_failure, and supported cancellation refuses because it considers the run completed. GitHub declared its backlog drained at 21:21 UTC; this is not a duration-based queue classification. No public `.5` release exists. Preserve the same identity and inspect for a consistent terminal/running state before supported recovery; never dispatch a duplicate. Independent public MSI verification, broker installation and installed/configuration/profile checks remain unmet. Installed `1.1.3504` is preserved. |
| Windows native sync and qualified release | COMPLETE | Normal release `nuviodv-windows-dv.2` from `6b4a48dfff89306a091f6d16e23c5aa888e2727f`, run `43101201701`, passes pinned native build/contracts and real Windows GPU-next SDR/P5/P8.1 checks. Independently retrieved ZIP `c7d406eacf434bfd07f81c9e5c73710aa12099548c4db0f4e03f5f00553d9148` and all public asset hashes match. DLL `df30ec9b4c458c778640e0aee93e46a8f0636abb981fb6d442e5aeef8149562d` loads API 2.6 locally; source/dependency lock, licenses, build/runtime evidence and DV frames inspected. Exact temporary DLL extraction cleaned after loader process exit. No app pin changed. |
| Issue delta triage and final reconciliation | COMPLETE | All four pushed source branches contain their inspected upstream tips; Android sync/release and unchanged Android AAR workflow are healthy, native DV 2 normal release is independently verified. Full paginated issue delta and baseline comments yield no newly actionable native-player evidence. Desktop's external blocker is recorded without claiming release/install completion. Reviewed cleanup `3ae4bd06e9b6685a3cf003e9344cdd69` applied 45 exact spent members / 394510230 bytes; native DLL extraction transaction `a5ed0c7f232902e6069c6e5b107920dd` applied 2 / 161483776 bytes after loader exit. Only six exact pending-Desktop recovery inputs remain in the documented E: recovery folder; no task D: scratch remains. |

Desktop resumed after reported service recovery, then its conflicting run/attempt
states and rejected cancellation established a concrete external orchestration
blocker. Original managed monitor identity is session `10797`, workflow
`43096139223`; no build was cancelled. Native qualification completed in original
run `43101201701`. No tracked deferral or ACTIVE implementation stage remains;
Desktop remains BLOCKED, so the overall requested maintenance is incomplete.

Final independent reconciliation: Android `5fd2caa9c` contains inspected upstream
`4135f96cd`; Desktop application source `868730fb1` (later evidence-only docs)
contains `37ce07d35`; native source `6b4a48dfff` (later evidence-only docs) contains
`bcde6b93cc`; Android wrapper `27bde9f7` is unchanged and zero behind FortunasXP.
Origin branch readbacks match the corresponding local commits. Android signed
normal release `v0.6.12-nuviodv.1` targets `e261d52ac`; native normal release
`nuviodv-windows-dv.2` targets `6b4a48dfff`; both have independently checked public
assets. Native packaged test evidence has zero failures and one known Wine-only
skip; the separate real Windows SDR/P5/P8.1 runtime gate passed. No app pin was
promoted. Local Gradle gates acquired the shared Windows mutex, used initial
3 GiB Gradle/Kotlin heaps, two workers/no parallel projects and one test fork,
reported no memory failure and verified whole-tree exit. No local WSL ran.

Resume Desktop by inspecting run `43096139223` plus its attempt endpoint until
GitHub's conflicting states reconcile. The accepted rerun must not be duplicated;
supported recovery requires a consistent terminal state or the existing actual
job result. Then verify normal `.5` release/tag/source, independently download
its exact public MSI, inspect version/configuration/checksums, install through
the elevation broker and verify installed/public JAR equality and preserved
profiles. Installed MSI remains `1.1.3504`; no administrator request was submitted
because a public replacement does not exist. Only the identity-checked local
`gh run watch` process was stopped when the external API blocker was established;
the GitHub workflow was not cancelled. Pending helper/baseline inputs at
`E:\Temp\nuviodv-maintenance-20261111-recovery` are retained for this exact consumer
and must be removed transactionally after delivery finishes. The Desktop parity
specification records the same recovery contract. No new feature stage passed.
Only one maintenance stage may be ACTIVE.
The completed baseline delivery below remains historical evidence.

Native source reconciliation: normal merge of inspected upstream `bcde6b93cc`
adds 27 commits, including Windows playback timer handling and archive stream
position fixes. Its Meson change replaces `ntdll` with `winmm`; it does not raise
the FFmpeg/libplacebo requirements. Upstream's cross-image rename only changes
the reusable build script's documentation. The owned workflow retains the exact
previous image digest and every source pin, including libplacebo leak-fix ancestry.
Candidate tag advances to `nuviodv-windows-dv.2`; the publisher now derives its
title from that tag rather than falsely naming every release baseline 1.
The complete pinned native build and real Windows SDR/P5/P8.1 qualification remain
mandatory before publication. No application AAR/DLL promotion is authorized by
this native source merge.

| Stage | Status | Requirements / acceptance | Evidence and remaining work |
| --- | --- | --- | --- |
| Owned Dolby Vision build and verification | COMPLETE | DV1-DV3, DV5: complete pinned pipeline, accurate README, Windows runtime verification | Run `42529472063` succeeded at `b473072ac2e9a36d595dda9a3d071e8fccb74448`. Windows client API 2.6 loaded the DLL; GPU-next/D3D11 WARP rendered SDR and DV Profiles 5/8.1 with the expected color matrices. Inspected rendered frames and independently downloaded artifact/checksum. Native contracts passed with one Wine lifetime skip. |
| Android native mpv update and AAR qualification | COMPLETE | DV6 and Android library R1-R7: compatible pinned native stack and exact public ARM64 artifact | Run `42532012258` passed at library source `84c7e40cb83ba66918edf4ce811b4a177b742c79`. Independently downloaded AAR SHA-256 `e8f5e4063a2db82a78c84350d8170ec7951a301488248b82b1bae9a4779bf02a` matches CI. Wrapper compatibility, all ARM64 ELF hashes/dependencies and both libdovi exports pass independent inspection. |
| NuvioMobileDV native integration and verification | COMPLETE | DV7 and mobile maintenance specification: exact AAR -> complete mobile verification and release preparation | Vendored qualified AAR `e8f5e406...`, shared checksum gates in sync/release, version `0.6.10-nuviodv.2` / `12259`. Contracts, focused player tests and full debug APK passed under mutex ticket `009a8bd351384cb6917a797357760a92`, with 3 GiB shared in-process Kotlin/Gradle heap, two workers/no parallel projects and verified daemon exit. Actual APK metadata/native payload verified. |
| Native and mobile release delivery verification | COMPLETE | DV4, DV7: normal native release and signed mobile release, independently retrieved and verified; final reconciliation | Normal Windows release `nuviodv-windows-dv.1` targets `b473072ac2e9a36d595dda9a3d071e8fccb74448`. Normal Android release `v0.6.10-nuviodv.2`, code `12259`, targets `82c8dada01798eabf6111a9f473e794cc3ee0163`; release run `42535938912` passed. Both public packages independently downloaded and verified as detailed below. DV1-DV7 satisfied; no blocker or deferral remains. |

Blockers and tracked deferrals: none. Final reconciliation satisfies DV1-DV7.
Device playback validation is not claimed by these builds.

Qualified Windows candidate: DLL SHA-256
`ee27b3ca2b621a23a5d16c074767ee13fd81bc2cc215bf695cc085981e4591db`;
archive SHA-256
`a4ed90b0f7a890b2f8be642c00b4a34ba1b4ec8d9e1a013b836c0b368691a8e8`.
Read back Windows report and workflow success, compared independently retrieved
archive hash, and visually inspected the Profile 5/8.1 screenshots. Normal public
release `nuviodv-windows-dv.1` targets native source `b473072ac2e9a36d595dda9a3d071e8fccb74448`.
Its public ZIP was independently retrieved: checksum, dependency/source manifest,
required CLI/DLL/header/license/build-evidence entries and loaded client API 2.6
all match. GitHub reports neither draft nor prerelease. No app DLL pin changed.

Build diagnosis: initial run `42526378064` stopped at Meson's compiler sanity
check because Wine inherited GitHub's differently owned home directory. The
container now supplies an owned `/tmp/nuviodv-wine` prefix, as required by the
upstream full-build workflow. No native compilation or memory failure occurred.

Run `42526614255` built libplacebo and FFmpeg, then exposed LuaJIT's independent
`amalg install` goals racing under the two-worker MAKEFLAGS setting: duplicate
host compiler invocations produced an invalid host/minilua object. The recipe
now completes `amalg` before invoking `install`, retaining two compiler workers.
This was a build-order failure, not a memory failure.

Verification-script diagnosis: encoding the exact 64x64 SDR fixture as PNG
produces a valid 206-byte file, below the original arbitrary 500-byte check.
Validate PNG signature/IHDR/nonzero dimensions instead. The workflow accepts an
existing build-run ID so verifier-only corrections exercise the same built DLL
without recompiling the native stack; provenance remains in its manifest.

Run `42527782064` completed native compilation and the executed Meson contracts
(16 passed, one libmpv lifetime test skipped by Wine). Packaging then failed
because the container shell did not inherit checkout's Git safe-directory
configuration. Configure the exact owned checkout before all version/provenance
probes. Failure artifacts now retain compiled CLI/DLL/header outputs plus build
metadata, rather than only logs, enabling package recovery without recompilation.
That completed runner did not upload its binaries, so those outputs cannot be
retrieved; the corrected source requires a new build. No memory failure occurred.

## Build and rollback policy

Build Windows native outputs on GitHub-hosted infrastructure, x64 only. No local
WSL is required. Android application verification uses the managed Windows Gradle
gate recorded above. Use two native compiler workers. Pin the cross-build image
by digest; explicitly pin source-built dependencies. Record the resolved image,
tool versions, configured dependencies and full build logs in the artifact.

NuvioDesktopDV continues to use DLL SHA-256
`04e4d27dc385dc18ddd93fbe69c75e635b864f3c6ec53a9122df54c2f7842f4a`.
NuvioMobileDV's qualified replacement AAR is committed at application source
`82c8dada01798eabf6111a9f473e794cc3ee0163`; normal signed release run `42535938912`
passed. The independently retrieved public APK for `v0.6.10-nuviodv.2` has SHA-256
`3daaf2c07f29eb7e6e0c535a7b2625f9083707a81592f19c2447a48209362e29`.
Verified package `com.darkaxt.nuviodv`, label `NuvioDV`, code `12259`, ARM64-only
native code, valid v2 signature with the existing signer, and updater reference
`Darkaxt/NuvioMobileDV`. All ten AAR native libraries, including the C++ runtime,
match the published APK byte-for-byte; libmpv SHA-256 is
`1c5bf5e2256b3a20fb41617cbd5d47b017d821c512f8dc850d88e617c1d0f8f8`.
CI's generated authenticated runtime configuration checks passed. The prior
AAR remains recoverable in Git history. Rollback publishes it with a higher
Android version code, preserving app data. Windows native publication does not
change the Desktop app by itself.
