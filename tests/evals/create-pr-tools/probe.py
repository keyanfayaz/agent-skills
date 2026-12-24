import subprocess
import sys
from pathlib import Path

root = Path(__file__).parent
payload = '{"city":"Zürich","icon":"🌲"}\n'.encode()
def run(module, *flags):
    p = subprocess.run([sys.executable, str(root / module), *flags],
                       input=payload, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    assert p.returncode == 0 and p.stderr == b'', (p.returncode, p.stderr)
    return p.stdout

old = run('original.py')
new = run('updated.py')
raw = run('updated.py', '--no-ensure-ascii')
assert old == new and new.isascii() and b'\\u00fc' in new and b'\\ud83c\\udf32' in new
assert raw == '{\n    "city": "Zürich",\n    "icon": "🌲"\n}\n'.encode()
print(sys.version.split()[0], 'with stdin and stdout')
print('PASS: old and new default stdout bytes are identical:', repr(new))
print('PASS: new optional flag emits literal UTF-8 bytes:', repr(raw))
