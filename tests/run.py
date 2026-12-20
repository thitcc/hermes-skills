from pathlib import Path
import subprocess,sys

root = Path(__file__).resolve().parents[1]
creator = root / 'skills/agent-skill-creation'
evaluator = root / 'skills/agent-skill-evaluation'
commands = [[root / 'tests/agent-skill-creation/test_authoring.py', '-v'],
            [root / 'tests/agent-skill-evaluation/test_contract.py', '-v'],
            [evaluator / 'scripts/test_discover.py', '-v'],
            [creator / 'scripts/validate.py', creator],
            [creator / 'scripts/validate.py', evaluator]]
for cmd in commands:
    subprocess.run([sys.executable, '-B', *cmd], check=True, cwd=root)
