"""Package contracts only; semantic decisions need the cases.json live evals."""

import importlib.util
from pathlib import Path
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]


def read_skill(platform):
    path = ROOT / platform / "luck-inquisitor/SKILL.md"
    opening, header, body = path.read_text(encoding="utf-8").split("---\n", 2)
    if opening:
        raise ValueError(f"Frontmatter must start the file: {path}")
    return yaml.safe_load(header), body


class PackageTests(unittest.TestCase):
    def test_host_specific_frontmatter(self):
        for host in ("claude", "codex"):
            with self.subTest(host=host):
                header, body = read_skill(host)
                self.assertEqual(header["name"], "luck-inquisitor")
                self.assertIsInstance(header["description"], str)
                self.assertTrue(header["description"].strip())
                self.assertTrue(body.strip())
                fields = {"name", "description"}
                if host == "claude":
                    fields.add("disable-model-invocation")
                    self.assertIs(header["disable-model-invocation"], True)
                self.assertEqual(set(header), fields)

    def test_codex_explicit_invocation_policy(self):
        config = yaml.safe_load((ROOT / "codex/luck-inquisitor/agents/openai.yaml").read_text())
        self.assertIs(config["policy"]["allow_implicit_invocation"], False)
        self.assertEqual(set(config), {"interface", "policy"})
        self.assertTrue(config["interface"]["display_name"].strip())
        description = config["interface"]["short_description"]
        self.assertGreaterEqual(len(description), 25)
        self.assertLessEqual(len(description), 64)

    def test_shared_review_logic_is_identical(self):
        self.assertEqual(read_skill("claude")[1], read_skill("codex")[1])

    def test_standalone_packages_have_no_symlink_dependencies(self):
        for host in ("claude", "codex"):
            for path in (ROOT / host / "luck-inquisitor").rglob("*"):
                with self.subTest(path=path.relative_to(ROOT)):
                    self.assertFalse(path.is_symlink())

    def test_checked_in_distribution_matches_sync_output(self):
        spec = importlib.util.spec_from_file_location("sync_packages", ROOT / "scripts/sync_packages.py")
        sync = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(sync)
        for path, content in sync.expected_files().items():
            with self.subTest(path=path.relative_to(ROOT)):
                self.assertEqual(path.read_text(encoding="utf-8"), content)


if __name__ == "__main__":
    unittest.main()
