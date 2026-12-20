#!/usr/bin/env python3
"""Read-only inventory, policy and gates. Run only explicitly selected checks."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess as sp
import sys
import tempfile
import yaml

HOME = Path(__file__).resolve().parents[1]
OPTIONS = dict(auto_commit=bool, auto_push=bool, auto_pr=bool,
               pr_mode=('draft', 'ready'), issues=('never', 'when_required'),
               merge=('never', 'approval', 'preauthorized'),
               required_checks=list, repair_attempts=int,
               commit_style=('strict', 'repository', 'conventional'), branch_prefix=str,
               release=('never', 'approval'))


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def call(*args, check=True):
    p = sp.run(args, stdout=sp.PIPE, stderr=sp.DEVNULL, timeout=45)
    if check:
        require(not p.returncode, args[0] + ' operation failed')
    return p


def git(*args, optional=False):
    p = call('git', '--no-optional-locks', *args, check=not optional)
    return os.fsdecode(p.stdout).rstrip('\n') if not p.returncode else None


def read(path):
    require(not path.is_symlink() and path.is_file() and path.stat().st_size < 65536,
            'Unsafe or missing configuration')
    raw = path.read_text()
    require(not any(isinstance(token, (yaml.tokens.AnchorToken, yaml.tokens.AliasToken))
                    for token in yaml.scan(raw)), 'YAML aliases disabled')
    data = yaml.safe_load(raw)
    require(type(data) is dict and len(yaml.compose(raw).value) == len(data),
            'Expected a mapping with unique keys')
    return data


def policy(override=None):
    cfg = read(HOME / 'config/default-policy.yml')
    require(cfg.keys() == OPTIONS.keys(), 'Invalid defaults')
    for layer in [cfg.copy()] + ([read(override)] if override else []):
        for k, v in layer.items():
            rule = OPTIONS.get(k)
            require(rule and (type(v) is type(rule[0]) and v in rule
                              if isinstance(rule, tuple) else type(v) is rule),
                    'Unknown or invalid policy field')
        cfg.update(layer)
        require(0 <= cfg['repair_attempts'] <= 5, 'Invalid retry limit')
        require(all(type(s) is str and s.strip() and s.isprintable()
                    for s in cfg['required_checks']), 'Invalid check name')
        require(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_/-]*', cfg['branch_prefix'])
                and '//' not in cfg['branch_prefix'], 'Invalid prefix')
    # Older configurations cannot switch off the message rules.
    cfg["commit_style"] = "strict"
    return cfg


def inventory():
    raw = git('status', '--porcelain=v1', '-z', '-uall', '--ignore-submodules=none')
    items = iter(raw.split('\0'))
    changes = []
    for line in items:
        if line:
            item = dict(xy=line[:2], path=line[3:])
            if 'R' in line[:2] or 'C' in line[:2]:
                item['from'] = next(items)
            changes.append(item)
    busy = [s for s in ('MERGE_HEAD','REVERT_HEAD','CHERRY_PICK_HEAD','rebase-merge',
                        'rebase-apply','sequencer','BISECT_START','index.lock')
            if Path(git('rev-parse', '--git-path', s)).exists()]
    ini = Path('platformio.ini')
    envs = []
    if ini.is_file() and not ini.is_symlink():
        envs = re.findall(r'(?m)^\s*\[env:([^\]\n]+)\]', ini.read_text())
    names = ['AGENTS.md','CONTRIBUTING.md','README*','TESTING*','Makefile','package.json',
             'pyproject.toml','CMakeLists.txt','platformio.ini','.github/workflows/*.y*ml',
             'test*','scripts/*test*','Cargo.toml','go.mod','.gitmodules','docs']
    return dict(root=os.getcwd(), branch=git('symbolic-ref','-q','--short','HEAD',optional=True),
                head=git('rev-parse','--verify','HEAD',optional=True),
                upstream=git('rev-parse','--abbrev-ref','@{u}',optional=True),
                remotes=git('remote').splitlines(), changes=changes, operations=busy,
                environments=envs, evidence=sorted({str(p) for n in names for p in Path().glob(n)}))


def github(remote):
    require(remote in git('remote').splitlines() and not remote.startswith('-'), 'Missing remote')
    url = git('remote','get-url',remote)
    m = re.fullmatch(r'(?:https://github\.com/|(?:ssh://)?git@github\.com[:/])([\w.-]+/[\w.-]+?)(?:\.git)?/?',url)
    require(m, 'Unsupported GitHub remote')
    require(shutil.which('gh'), 'Missing gh')
    os.environ.pop('GH_REPO',None)
    os.environ.update(GH_HOST='github.com', GH_PROMPT_DISABLED='1')
    require(not call('gh','auth','status','-h','github.com',check=False).returncode,
            'GitHub authentication unavailable')
    return m[1]


def ci(repo, number, cfg):
    fields = 'headRefOid,statusCheckRollup,reviewDecision,mergeStateStatus,isDraft'
    data = json.loads(call('gh','pr','view',str(number),'-R',repo,'--json',fields).stdout)
    checks = []
    for c in data.pop('statusCheckRollup') or []:
        checks.append((c.get('name') or c.get('context'), c.get('conclusion') or c.get('state') or c.get('status')))
    missing = sorted(set(cfg['required_checks']) - {n for n,s in checks})
    head = data.get('headRefOid')
    emit(dict(data, checks=checks, missing=missing))
    require(head and head == git('rev-parse','HEAD'), 'PR head differs from checkout')
    if any(s in ('FAILURE','ERROR','CANCELLED','TIMED_OUT','ACTION_REQUIRED','STARTUP_FAILURE','STALE') for _,s in checks):
        sys.exit(1)
    if missing or not checks or any(s != 'SUCCESS' for _,s in checks):
        sys.exit(2)


def emit(obj):
    print(json.dumps(obj, ensure_ascii=True))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('action',choices=['inspect','policy','preflight','run','ci','release','validate'])
    parser.add_argument('--remote', default='origin')
    parser.add_argument('--pr', type=int)
    parser.add_argument('args', nargs='*')
    a = parser.parse_args()
    if a.action == 'validate':
        policy(HOME/'config/repository-rules.yml')
        front, body = (HOME/'SKILL.md').read_text().split('---\n')[1:3]
        meta = yaml.safe_load(front)
        require(meta['name']==HOME.name=='git-github-engineer' and
                0 < len(meta['description']) <= 1024 and body.strip(), 'Invalid skill')
        require(read(HOME/'agents/openai.yaml')['policy']['allow_implicit_invocation'] is True,'Activation disabled')
        for path in (HOME/'scripts').glob('*.py'):
            require(os.access(path,os.X_OK),'Missing executable permission')
            compile(path.read_bytes(),str(path),'exec')
        print('Validation passed')
        return
    os.chdir(git('rev-parse','--show-toplevel'))
    state = inventory()
    if a.action == 'inspect':
        emit(state)
        return
    override = Path('.git-github-engineer.yml')
    cfg = policy(override if os.path.lexists(override) else None)
    if cfg['merge'] == 'preauthorized':
        require(override.is_file() and
                git('rev-parse','--verify','HEAD:'+override.name,optional=True)
                == git('hash-object','--no-filters','--',override.name),
                'Merge preauthorization requires an unchanged committed policy')
    if a.action == 'policy':
        emit(cfg)
        return
    if a.action == 'ci':
        require(a.pr and a.pr>0, 'Supply --pr NUMBER')
        return ci(github(a.remote),a.pr,cfg)
    require(not state['operations'] and not git('ls-files','-u'), 'Operation or conflict in progress')
    if a.action == 'run':
        require(a.args,'Supply -- COMMAND [ARG...]')
        with tempfile.NamedTemporaryFile(prefix='engineering-',delete=False,dir='/tmp') as log:
            emit(dict(private_log=log.name))
            result = sp.run(a.args,stdout=log,stderr=sp.STDOUT)
        emit(dict(result='failed' if result.returncode else 'passed',code=result.returncode))
        sys.exit(result.returncode)
    require(state['branch'] and not state['changes'], 'Dirty or detached checkout')
    if a.action == 'release':
        require(state['head'] and cfg['release']!='never','Release disabled or unborn')
        require(len(a.args)==1 and re.fullmatch('[A-Za-z0-9][A-Za-z0-9._-]*',a.args[0]),'Supply proposed tag')
        ref='refs/tags/'+a.args[0]
        git('check-ref-format',ref)
        require(not git('show-ref','--verify','--hash',ref,optional=True),'Local tag exists')
        require(a.remote in state['remotes'] and not a.remote.startswith('-'),'Missing remote')
        require(call('git','ls-remote','--exit-code','--refs',a.remote,ref,check=False).returncode==2,
                'Remote tag exists or lookup failed')
        print('Tag available only. Verify release gates separately.')
    else:
        print('Clean attached checkout')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, yaml.YAMLError, sp.TimeoutExpired):
        sys.exit('Invalid input, missing dependency or operation unavailable')
