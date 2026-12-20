import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Messages(unittest.TestCase):
    def verify(self, text, valid, pr=False):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'message'
            path.write_text(text)
            cmd = [ROOT/'scripts/check_message.py', '--pr'] if pr else [ROOT/'hooks/commit-msg']
            result = subprocess.run([*cmd, path], capture_output=True)
            self.assertEqual(result.returncode, 0 if valid else 1, text)

    def test_types(self):
        for kind in 'feat fix refactor docs style build chore'.split():
            self.verify(kind + '(parser): validate input records', True)
        self.verify('docs: explain release checks\n\nReaders need a rollback path.\n', True)

    def test_reject(self):
        for title in ['ci: add jobs', 'test: add tests', 'fix: update code',
                      'feat: Added checks', 'fix: fixes errors', 'fix: repair ' + 'x'*60,
                      'fix: repair data\nmissing space', 'fix: repair data\n\nCo-Authored-By: helper']:
            self.verify(title, False)

    def test_pr(self):
        self.verify('A short title', True, True)
        self.verify('Summary\nGenerated with a helper', False, True)


if __name__ == '__main__':
    unittest.main()
