import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ENGINE = Path(__file__).resolve().parents[1]/'scripts/engine.py'


class Tests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.bin = self.root/'bin'
        self.bin.mkdir()
        self.repo = self.root/'repo'
        self.repo.mkdir()
        self.env = dict(PATH=str(self.bin), HOME=tmp.name, GIT_CONFIG_NOSYSTEM='1')
        for name in ['git','python3']:
            (self.bin/name).symlink_to(shutil.which(name))
        self.git('init','-q')

    def git(self,*args):
        return subprocess.check_output(['git',*args],env=self.env,cwd=self.repo)

    def run_e(self,*args,code=0):
        p = subprocess.run([ENGINE,*args],cwd=self.repo,env=self.env,capture_output=True,text=True)
        self.assertEqual(p.returncode,code,p.stderr+p.stdout)
        return p.stdout+p.stderr

    def fake(self,name,body):
        f=self.bin/name
        f.unlink(missing_ok=True)
        f.write_text('#!/bin/sh\n'+body+'\n')
        f.chmod(0o700)

    def test_validation(self):
        self.run_e('validate')

    def test_dirty(self):
        self.run_e('preflight')
        (self.repo/'a\nb').write_text('sensitive content')
        self.git('add','--','a\nb')
        (self.repo/'a\nb').unlink()
        (self.repo/'platformio.ini').write_text('[env:esp]\n[env:native]\n')
        before=self.git('status','--porcelain','-z')
        result=json.loads(self.run_e('inspect'))
        self.assertEqual(result['environments'],['esp','native'])
        self.assertIn(dict(xy='AD',path='a\nb'),result['changes'])
        self.assertIn('Dirty',self.run_e('preflight',code=1))
        self.assertEqual(before,self.git('status','--porcelain','-z'))

    def test_operation(self):
        (self.repo/'.git/rebase-merge').mkdir()
        self.assertIn('progress',self.run_e('preflight',code=1))

    def test_automation(self):
        defaults = json.loads(self.run_e('policy'))
        for key in ('auto_commit', 'auto_push', 'auto_pr'):
            self.assertIs(defaults[key], True)
        self.assertEqual(defaults['pr_mode'], 'draft')
        for key in ('release', 'merge'):
            self.assertEqual(defaults[key], 'approval')
        (self.repo/'.git-github-engineer.yml').write_text('auto_push: false\nauto_pr: false\n')
        local = json.loads(self.run_e('policy'))
        self.assertEqual(local, dict(defaults, auto_push=False, auto_pr=False))

    def test_policy(self):
        self.assertEqual(json.loads(self.run_e("policy"))["commit_style"], "strict")
        f=self.repo/'.git-github-engineer.yml'
        f.write_text("commit_style: conventional")
        self.assertEqual(json.loads(self.run_e("policy"))["commit_style"], "strict")
        f.write_text('auto_push: false')
        self.assertFalse(json.loads(self.run_e('policy'))['auto_push'])
        for value in ['auto_push: 1','merge: always','merge: preauthorized','unknown: true','repair_attempts: 6',
                      'required_checks: [false]','auto_pr: true\nauto_pr: false','!!python/object:bad {}']:
            f.write_text(value)
            self.run_e('policy',code=1)
        f.unlink()
        f.symlink_to(ENGINE)
        self.run_e('policy',code=1)

    def test_logs(self):
        for code in (0,7):
            out=self.run_e('run','--','/bin/sh','-c',f'echo private; echo diagnostic >&2; exit {code}',code=code)
            path=Path(json.loads(out.splitlines()[0])['private_log'])
            self.addCleanup(path.unlink)
            self.assertEqual(path.stat().st_mode&0o777,0o600)
            self.assertEqual(path.read_text(),'private\ndiagnostic\n')
            self.assertNotIn('diagnostic',out)

    def test_unavailable(self):
        args=['ci','--pr','4']
        self.assertIn('Missing remote',self.run_e(*args,code=1))
        self.git('remote','add','origin','https://secret@github.com/a/b.git')
        self.assertNotIn('secret',self.run_e(*args,code=1))
        self.git('remote','set-url','origin','git@github.com:a/b.git')
        self.assertIn('Missing gh',self.run_e(*args,code=1))
        self.fake('gh','echo sensitive >&2; exit 1')
        out=self.run_e(*args,code=1)
        self.assertIn('authentication unavailable',out)
        self.assertNotIn('sensitive',out)

    def mock_head(self):
        self.fake('git','if [ "$*" = "--no-optional-locks rev-parse HEAD" ] || [ "$*" = "--no-optional-locks rev-parse --verify HEAD" ]; then echo abc; else exec '+shutil.which('git')+' "$@"; fi')

    def test_checks(self):
        self.mock_head()
        self.git('remote','add','origin','https://github.com/a/b.git')
        for result,head,code in [('SUCCESS','abc',0),('FAILURE','abc',1),('SUCCESS','old',1),
                                 ('PENDING','abc',2),('SKIPPED','abc',2),(None,'abc',2)]:
            data=dict(headRefOid=head,statusCheckRollup=[dict(name='unit',conclusion=result)] if result else [])
            self.fake('gh',"""if [ "$1" = auth ]; then exit 0; fi
[ "$5" = a/b ] || exit 9
echo '"""+json.dumps(data)+"'")
            self.run_e('ci','--pr','4',code=code)
        (self.repo/'.git-github-engineer.yml').write_text('required_checks: [other]')
        self.assertIn('other',self.run_e('ci','--pr','4',code=2))

    def test_release(self):
        self.run_e('release','v1',code=1)
        self.mock_head()
        self.git('init','--bare','-q',str(self.root/'remote'))
        self.git('remote','add','origin',str(self.root/'remote'))
        self.run_e('release','v1','--remote','origin')
        self.run_e('release','bad..tag',code=1)
        self.assertFalse(self.git('ls-remote','origin'))


if __name__=='__main__':
    unittest.main()
