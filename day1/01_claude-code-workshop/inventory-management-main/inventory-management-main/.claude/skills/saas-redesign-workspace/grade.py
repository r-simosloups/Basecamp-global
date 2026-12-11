"""Programmatic grader for saas-redesign evals.

Usage: python grade.py <iteration-dir>
Writes grading.json into every <case>/<config>/ run directory.
"""
import json
import os
import re
import subprocess
import sys
import glob

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
FIXTURE = os.path.join(REPO, '.claude', 'skills', 'saas-redesign', 'evals', 'minimal-topnav-app', 'files')

CASES = {
    'inventory-app-sidebar': {'app': 'client', 'orig': os.path.join(REPO, 'client'), 'offset': '70px',
                              'widgets': ['LanguageSwitcher', 'ProfileMenu'], 'i18n': True},
    'polish-only-request': {'app': 'client', 'orig': os.path.join(REPO, 'client'), 'offset': '70px',
                            'widgets': ['LanguageSwitcher', 'ProfileMenu'], 'i18n': True},
    'minimal-topnav-app': {'app': '.', 'orig': FIXTURE, 'offset': '64px',
                           'widgets': ['UserMenu'], 'i18n': False},
}

EMOJI = re.compile('[\U0001F300-\U0001FAFF\u2600-\u26FF\u2700-\u27BF]')


def read(p):
    try:
        with open(p, encoding='utf-8') as f:
            return f.read()
    except OSError:
        return ''


def src_files(app, exts=('.vue', '.js', '.css', '.ts')):
    out = []
    for root, dirs, files in os.walk(os.path.join(app, 'src')):
        for fn in files:
            if fn.endswith(exts):
                out.append(os.path.join(root, fn))
    return out


def routes(app):
    text = read(os.path.join(app, 'src', 'main.js'))
    for p in glob.glob(os.path.join(app, 'src', 'router', '*.*')):
        text += read(p)
    return re.findall(r"path:\s*['\"]([^'\"]+)['\"]", text)


def build(app):
    env = dict(os.environ)
    env['PATH'] = r'C:\Program Files\nodejs;' + env.get('PATH', '')
    try:
        r = subprocess.run('npm run build', cwd=app, shell=True, capture_output=True, text=True,
                           timeout=300, env=env, encoding='utf-8', errors='replace')
        ok = r.returncode == 0
        tail = (r.stdout + r.stderr).strip().splitlines()[-2:]
        return ok, ' | '.join(tail)
    except Exception as e:  # noqa
        return False, str(e)


def grade(run_dir, case):
    cfg = CASES[case]
    app = os.path.normpath(os.path.join(run_dir, 'outputs', cfg['app']))
    exps = []

    def add(text, passed, evidence):
        exps.append({'text': text, 'passed': bool(passed), 'evidence': evidence})

    files = src_files(app)
    all_src = {f: read(f) for f in files}
    app_vue = read(os.path.join(app, 'src', 'App.vue'))

    ok, tail = build(app)
    add('The production build (npm run build) succeeds', ok, tail)

    headers = re.findall(r'<header\b.*?</header>', app_vue, re.S)
    bad = [h for h in headers if 'router-link' in h]
    add('The root layout no longer has a top header containing the route links', not bad,
        f'{len(headers)} <header> block(s) in App.vue, {len(bad)} contain router-link')

    nav_files = [f for f, s in all_src.items() if f.endswith('.vue') and re.search(r'<nav\b[^>]*aria-label', s)]
    nav_text = ''.join(all_src[f] for f in nav_files) + app_vue
    rts = routes(app)
    missing = [r for r in rts if not re.search(r"""to(?:=|\s*:)\s*["']%s["']""" % re.escape(r), nav_text)]
    is_sidebar = bool(re.search(r'sidebar|side-nav|sidenav', ''.join(all_src[f] for f in nav_files) + app_vue, re.I))
    add('A labelled sidebar <nav aria-label> links to every route defined in the router',
        nav_files and not missing and is_sidebar,
        f'nav files: {[os.path.relpath(f, app) for f in nav_files]}; routes {rts}; missing {missing}; sidebar naming: {is_sidebar}')

    css = ''.join(all_src.values())
    root_blocks = re.findall(r':root\s*\{(.*?)\}', css, re.S)
    space_vars = set()
    for b in root_blocks:
        space_vars |= set(re.findall(r'--(?:space|spacing|sp|gap)[-\w]*', b))
    add('A spacing scale of at least 6 CSS custom properties is defined in :root', len(space_vars) >= 6,
        f'{len(space_vars)} spacing vars: {sorted(space_vars)[:12]}')

    def deps(p):
        try:
            d = json.load(open(os.path.join(p, 'package.json'), encoding='utf-8'))
            return {k: sorted((d.get(k) or {}).keys()) for k in ('dependencies', 'devDependencies')}
        except Exception:
            return None
    add('No dependencies were added or removed in package.json', deps(app) == deps(cfg['orig']),
        f'now {deps(app)} vs orig {deps(cfg["orig"])}')

    off = cfg['offset']
    hits = [os.path.relpath(f, app) for f, s in all_src.items() if re.search(r'top:\s*' + re.escape(off), s)]
    add(f'No sticky offset tied to the old header height (top: {off}) remains', not hits, f'files with top: {off}: {hits}')

    def emoji_count(root):
        return sum(len(EMOJI.findall(read(f))) for f in src_files(root, ('.vue',)))
    e_now, e_orig = emoji_count(app), emoji_count(cfg['orig'])
    add('No emojis were added to .vue files', e_now <= e_orig, f'{e_now} emoji-range chars now vs {e_orig} originally')

    missing_w = [w for w in cfg['widgets'] if not re.search(r'<%s\b' % w, ''.join(s for f, s in all_src.items() if f.endswith('.vue')))]
    add('Header widgets (%s) are still rendered in the new layout' % ', '.join(cfg['widgets']), not missing_w,
        f'missing: {missing_w}')

    if cfg['i18n']:
        en = read(os.path.join(app, 'src', 'locales', 'en.js'))
        ja = read(os.path.join(app, 'src', 'locales', 'ja.js'))
        hard = re.search(r""">\s*Reports\s*<|label:\s*['"]Reports['"]""", nav_text)
        both = re.search(r'\breports\s*:', en) and re.search(r'\breports\s*:', ja)
        add('The Reports nav label is translated (key in en.js and ja.js, not hard-coded)', both and not hard,
            f'key in en+ja: {bool(both)}; hard-coded in nav: {bool(hard)}')

    passed = sum(e['passed'] for e in exps)
    result = {'expectations': exps,
              'summary': {'passed': passed, 'failed': len(exps) - passed, 'total': len(exps),
                          'pass_rate': round(passed / len(exps), 2)}}
    json.dump(result, open(os.path.join(run_dir, 'grading.json'), 'w', encoding='utf-8'), indent=2)
    return result


if __name__ == '__main__':
    it = sys.argv[1]
    only = sys.argv[2:]  # optional "case/config" filters
    for case in CASES:
        for cfgname in ('with_skill', 'without_skill'):
            key = f'{case}/{cfgname}'
            rd = os.path.join(it, case, cfgname)
            if not os.path.isdir(rd) or (only and key not in only):
                continue
            r = grade(rd, case)
            print(key, r['summary'])
