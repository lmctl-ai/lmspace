"""Exercise gallery data handoff without renderers or network access."""
import re, subprocess, tempfile
from pathlib import Path
from invocation import compiler_cmd

root = Path.cwd()
count = 0
with tempfile.TemporaryDirectory(prefix='example-data-', dir=root / 'build') as scratch:
    scratch = Path(scratch)
    for source in sorted((root / 'examples').glob('*.lms')):
        text = source.read_text()
        assert 'r.stdout' not in text, source
        if 'output = read_file(' not in text:
            continue
        # This example needs downloaded NASA kernels; covered by the network gate.
        if source.name == 'viz_spice_time.lms':
            continue
        end = re.search(r'^output = read_file\([^\n]+\);$', text, re.M)
        assert end, source
        text = text[:end.end()] + '\nrequire(output != "", "empty host data file");\n'
        # Force the binary under test; this regression must never install a release.
        text = text.replace(' install="github:lmctl-ai/lmspace@latest"', '')
        program = scratch / source.name
        program.write_text(text)
        result = subprocess.run(compiler_cmd() + [str(program)],
                                cwd=scratch, capture_output=True, text=True, timeout=300)
        assert result.returncode == 0, (source.name, result.stdout, result.stderr)
        data = scratch / 'build' / 'examples' / (source.stem + '-output.txt')
        assert data.is_file() and data.stat().st_size > 0, source
        count += 1
assert count == 16, count
print(f'PASS {count} offline gallery data handoffs (NASA kernel example requires network)')
