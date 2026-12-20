from pathlib import Path
import re
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Guide(unittest.TestCase):
    def test_links(self):
        notes = [ROOT/'README.md', *(ROOT/'references').glob('*.md')]
        for note in notes:
            text = note.read_text()
            self.assertEqual(text.count('```') % 2, 0, note)
            for name in re.findall(r'\[\[([\w-]+)\]\]', text):
                self.assertIn(name, {p.stem for p in notes}, note)
            for path in re.findall(r'\]\(([^)]+)\)', text):
                if not path.startswith('https://'):
                    self.assertTrue((note.parent/path).is_file(), (note, path))

    def test_linked_hook(self):
        with tempfile.TemporaryDirectory() as tmp:
            hook = Path(tmp)/'commit-msg'
            hook.symlink_to(ROOT/'hooks/commit-msg')
            subprocess.run([hook, ROOT/'templates/commit-template.md'], check=True)
