"""Unit tests for the offline repository guardrail."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.check_repository import check, local_reference


class RepositoryCheckTests(unittest.TestCase):
    def test_paths(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            source = root / 'README.md'
            source.write_text('test')
            (root / 'good.txt').write_text('test')
            self.assertIsNone(local_reference(root, source, 'good.txt'))
            self.assertIsNone(local_reference(root, source, 'https://example.com'))
            self.assertEqual(local_reference(root, source, 'missing.txt'), 'missing local file')
            self.assertEqual(local_reference(root, source, '../outside.txt'), 'reference escapes repository')
            self.assertEqual(local_reference(root, source, 'javascript:alert(1)'), 'javascript reference is not allowed')

    def test_unsafe_demo_and_restricted_artifact(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / 'demo.html').write_text('<form><label for="missing">Name</label></form>')
            (root / 'archive.db').touch()
            errors, *_ = check(root)
            self.assertTrue(any('static demo can submit data' in e for e in errors))
            self.assertTrue(any('default to GET' in e for e in errors))
            self.assertTrue(any('missing label target' in e for e in errors))
            self.assertTrue(any('restricted artifact' in e for e in errors))

    def test_safe_demo(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / 'demo.html').write_text(
                """<meta http-equiv="Content-Security-Policy" content="form-action 'none'">
                <form method="post"><label for="test">Name</label><input id="test"></form>"""
            )
            self.assertEqual(check(root)[0], [])


if __name__ == '__main__':
    unittest.main()
