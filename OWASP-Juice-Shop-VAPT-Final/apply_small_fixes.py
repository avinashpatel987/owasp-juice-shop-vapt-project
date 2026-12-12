from pathlib import Path
import zipfile, hashlib, os, shutil

root = Path('/mnt/data/_smallfix/juice-shop-vapt-final')

# 1) Correct the F-002 screenshot reference.
p = root / 'docs/findings/f-002-dom-xss-search.md'
s = p.read_text(encoding='utf-8')
s = s.replace('01-script-execution-alert.png', '01-dom-xss-alert.png')
p.write_text(s, encoding='utf-8')

# 2) Reflect the browser actually visible in the captures.
p = root / 'docs/assessment-report.md'
s = p.read_text(encoding='utf-8')
s = s.replace(
    '**Tools:** Burp Suite browser and Repeater, Firefox/Chromium browser, Docker Compose',
    '**Tools:** Burp Suite browser (Chromium), Burp Repeater, Docker Compose'
)
s = s.replace(
    'the supplied Burp screenshot shows a later send.',
    'the Burp screenshot shows a later send.'
)
s = s.replace(
    'The F-004 and F-005 exported GET requests include `Content-Length: 26`; in those exports, `Connection: keep-alive` appears after the header/body separator. The text files are preserved as exported rather than rewritten to look like clean captures. The recorded responses were `200 OK`, and the requests did not contain a cookie or authorization header.',
    'An extra blank line in my F-004 and F-005 requests put the `Connection: keep-alive` header in the body. The recorded responses were `200 OK`, and neither request contained a cookie or authorization header.'
)
p.write_text(s, encoding='utf-8')

# 3) Explain the request-format issue directly in F-004 and F-005.
for rel in ['docs/findings/f-004-public-metrics.md', 'docs/findings/f-005-public-confidential-file.md']:
    p = root / rel
    s = p.read_text(encoding='utf-8')
    if 'f-004-' in rel:
        old = 'The saved request export contains `Content-Length: 26`; `Connection: keep-alive` appears after the header/body separator. The export is retained as captured and is not presented as a clean, bodyless GET.'
    else:
        old = 'The content is fictional Juice Shop training data. The saved request export contains `Content-Length: 26`; `Connection: keep-alive` appears after the header/body separator. The export is retained as captured and is not presented as a clean, bodyless GET.'
    if 'f-004-' in rel:
        new = 'An extra blank line in my request put the `Connection: keep-alive` header in the body.'
    else:
        new = 'The content is fictional Juice Shop training data. An extra blank line in my request put the `Connection: keep-alive` header in the body.'
    if old not in s:
        raise RuntimeError(f'Expected wording not found in {rel}')
    p.write_text(s.replace(old, new), encoding='utf-8')

# 4) Correct what the results README says the CSV contains.
p = root / 'results/README.md'
p.write_text(
    '# Test register\n\n'
    '`test-register.csv` records the six tests, their outcomes, CVSS v3.1 scores and an evidence-status summary for each test. '
    'It does not list individual evidence file paths; those are documented in the finding notes and `evidence/README.md`.\n',
    encoding='utf-8'
)

# 5) Rename the F-001 screenshots so the names match the observed sequence.
shots = root / 'evidence/f-001-sql-injection-login/screenshots'
old_admin = shots / '02-admin-session.png'
old_bypass = shots / '03-auth-bypass.png'
tmp = shots / 'tmp-screenshot-rename.png'
if not old_admin.exists() or not old_bypass.exists():
    raise RuntimeError('Expected F-001 screenshots are missing')
old_bypass.rename(tmp)
old_admin.rename(shots / '03-admin-session.png')
tmp.rename(shots / '02-auth-bypass.png')

# Update references to the renamed F-001 images.
p = root / 'docs/findings/f-001-sql-injection-login.md'
s = p.read_text(encoding='utf-8')
s = s.replace('screenshots/02-admin-session.png', 'screenshots/03-admin-session.png')
s = s.replace('screenshots/03-auth-bypass.png', 'screenshots/02-auth-bypass.png')
p.write_text(s, encoding='utf-8')

p = root / 'evidence/README.md'
s = p.read_text(encoding='utf-8')
s = s.replace('login test, admin-session and bypass screenshots', 'login error, bypass response and administrator-session screenshots')
p.write_text(s, encoding='utf-8')

# Create updated archive.
out = Path('/mnt/data/OWASP-Juice-Shop-VAPT-Small-Fixes.zip')
if out.exists():
    out.unlink()
with zipfile.ZipFile(out, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for f in sorted(root.parent.rglob('*')):
        if f.is_file():
            z.write(f, f.relative_to(root.parent))

# Report verification.
print(f'Created: {out} ({out.stat().st_size} bytes)')
print('\nUpdated report tools line:')
for line in (root / 'docs/assessment-report.md').read_text(encoding='utf-8').splitlines():
    if line.startswith('**Tools:**'):
        print(line)
print('\nF-001 screenshot files:')
for f in sorted(shots.glob('*.png')):
    print(f.name, hashlib.sha256(f.read_bytes()).hexdigest())
print('\nRelevant stale references remaining:')
for phrase in ['01-script-execution-alert.png', 'Firefox/Chromium', 'supplied Burp screenshot', 'retained as captured', 'records the six tests, their outcomes, CVSS v3.1 scores and evidence locations']:
    hits=[]
    for f in root.rglob('*'):
        if f.is_file() and f.suffix.lower() in {'.md','.txt','.csv'}:
            if phrase in f.read_text(encoding='utf-8', errors='replace'):
                hits.append(str(f.relative_to(root)))
    print(phrase, '=>', hits)
