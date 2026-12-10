"""Hosts run the scripts in isolated mode from any directory; a run leaves nothing beside them."""
import ast
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "skills" / "text-deslop" / "scripts"
ENTRY_POINTS = sorted(p for p in SCRIPTS.glob("*.py") if 'if __name__ == "__main__":' in p.read_text(encoding="utf-8"))


class ScriptInvocationTests(unittest.TestCase):
    def test_entry_points_run_isolated_from_another_directory_without_bytecode(self):
        self.assertEqual({p.stem for p in ENTRY_POINTS},
                         {"comparison", "contract_check", "detect", "findings", "preserve_check", "snapshot", "status"})
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / "scripts"
            shutil.copytree(SCRIPTS, copy, ignore=shutil.ignore_patterns("__pycache__"))
            for script in ENTRY_POINTS:
                with self.subTest(script=script.name):
                    run = subprocess.run([sys.executable, "-I", str(copy / script.name), "--help"],
                                         cwd=tmp, capture_output=True, text=True)
                    self.assertEqual(run.returncode, 0, run.stderr)
            self.assertEqual(list(copy.rglob("__pycache__")), [])

    def test_scripts_import_only_the_standard_library_and_each_other(self):
        siblings = {p.stem for p in SCRIPTS.glob("*.py")}
        for script in SCRIPTS.glob("*.py"):
            tree = ast.parse(script.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                names = ([a.name for a in node.names] if isinstance(node, ast.Import)
                         else [node.module] if isinstance(node, ast.ImportFrom) and node.level == 0 else [])
                for name in names:
                    top = name.split(".")[0]
                    with self.subTest(script=script.name, module=name):
                        self.assertTrue(top in sys.stdlib_module_names | siblings,
                                        f"{script.name} imports {name}: scripts stay standard library only "
                                        "so a symlinked skill needs no install")


if __name__ == "__main__":
    unittest.main()
