"""Run publish.py with a fake gh: python TOOLS/nuviodv/test_publish.py"""
import json
from pathlib import Path
import runpy
import shutil
import sys
import tempfile
import unittest
from unittest import mock

SOURCE = Path(__file__).parent


class PublishTest(unittest.TestCase):
    def publish(self, tag, kind, tags=(), releases=(), version="0.42.0-UNKNOWN"):
        """Return the arguments of gh release create and the notes."""
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            tools = root / "TOOLS/nuviodv"
            tools.mkdir(parents=True)
            for name in ("publish.py", "release_tag.py"):
                shutil.copy(SOURCE / name, tools)
            (root / "MPV_VERSION").write_text(version)
            (tools / "sources.json").write_text(json.dumps({"release": tag, "kind": kind}))
            (root / "verification-warp.json").write_text('{"mpv_source": "abc"}')
            created = []

            def gh(command, **options):
                if command[1] == "api":
                    answer = [{"ref": f"refs/tags/{name}"} for name in tags]
                elif command[2] == "list":
                    answer = [{"tagName": name} for name in releases]
                else:
                    created.append(command)
                    return mock.Mock()
                return mock.Mock(stdout=json.dumps(answer))

            sys.modules.pop("release_tag", None)
            with mock.patch("subprocess.run", gh), mock.patch.object(sys, "argv", ["publish.py", folder]), \
                    mock.patch.object(sys, "path", [str(tools), *sys.path]):
                try:
                    runpy.run_path(str(tools / "publish.py"))
                except SystemExit as refused:
                    self.assertEqual([], created)
                    return str(refused), None
            return created[0], (root / "release-notes.md").read_text()

    def test_both_kinds_publish_the_first_new_tag(self):
        old = ["nuviodv-windows-dv.14", "nuviodv-windows-ajn.3", "v0.42.0"]
        for kind, name, latest in (("dolby-vision", "Dolby Vision", "true"), ("animejanai", "AnimeJaNai", "false")):
            with self.subTest(kind):
                command, notes = self.publish("0.42.0.15", kind, releases=old)
                self.assertEqual("0.42.0.15", command[3])
                self.assertIn(f"--latest={latest}", command)
                self.assertIn(name, command[command.index("--title") + 1])
                self.assertIn("`abc`", notes)
                self.assertEqual(kind == "animejanai", "AnimeJaNai-capable" in notes)

    def test_counts_on_as_numbers_and_restarts_with_mpv(self):
        for tag, published, version in (("0.42.0.16", ["0.42.0.15"], "0.42.0"), ("0.42.0.100", ["0.42.0.99"], "0.42.0"),
                                        ("0.43.0.1", ["0.42.0.99"], "0.43.0-UNKNOWN")):
            with self.subTest(tag):
                self.assertEqual(tag, self.publish(tag, "animejanai", published, version=version)[0][3])

    def test_refuses_repeated_low_and_old_tags(self):
        for tag, tags, releases in (("0.42.0.15", ["0.42.0.15"], []), ("0.42.0.15", [], ["0.42.0.15"]),
                                    ("0.42.0.99", ["0.42.0.100"], []), ("0.42.0.14", [], [])):
            with self.subTest(tag):
                self.assertIn("next free tag", self.publish(tag, "dolby-vision", tags, releases)[0])
        for tag in ("nuviodv-windows-dv.15", "nuviodv-windows-ajn.4", "0.43.0.1", "0.42.0", "v0.42.0.15"):
            with self.subTest(tag):
                self.assertIn("before the build", self.publish(tag, "animejanai")[0])

    def test_refuses_an_unknown_kind(self):
        self.assertIn("Unknown kind", self.publish("0.42.0.15", "other")[0])

    def test_this_branch_names_its_kind(self):
        self.assertIn(json.loads((SOURCE / "sources.json").read_text())["kind"], ("dolby-vision", "animejanai"))


if __name__ == "__main__":
    unittest.main()
