import importlib.metadata as metadata
import os
import random
import subprocess
import sys
from pathlib import Path

from passgen import (__version__, generate_passphrase, generate_password,
                     password_strength_bits)
from passgen.core.gen import DIGITS, LOWER, SYMBOLS, UPPER
from passgen.core.words import WORDS

dist = metadata.distribution("passgen")
assert dist.version == "1.0.1" == __version__
assert dist.metadata["Requires-Python"] == ">=3.9"
assert dist.metadata.get_all("Requires-Dist") is None
files = {str(item) for item in dist.files or []}
top_levels = {
    name.split("/", 1)[0] for name in files
    if not name.endswith("/")
    and not name.split("/", 1)[0].endswith(".dist-info")
    and not name.startswith("../")
}
assert top_levels == {"passgen"}, top_levels
entry_name = next(name for name in files if name.endswith("entry_points.txt"))
entry_points = dist.locate_file(entry_name).read_text(encoding="utf-8")
assert "passgen = passgen.cli:main" in entry_points

executable_name = "passgen.exe" if os.name == "nt" else "passgen"
root = Path(sys.executable).parent
candidates = [root / executable_name, root / "Scripts" / executable_name]
executable = next((path for path in candidates if path.is_file()), None)
assert executable is not None, candidates

env = os.environ.copy()
env["PYTHONIOENCODING"] = "cp1252:strict"
env["PYTHONUTF8"] = "0"
env["PYTHONPATH"] = ""


def run(*args, expected=0):
    result = subprocess.run(
        args, env=env, capture_output=True, text=True, encoding="utf-8",
    )
    assert result.returncode == expected, result.stderr
    return result


assert run(sys.executable, "-m", "passgen", "--version").stdout.strip() == "passgen 1.0.1"
assert run(str(executable), "--version").stdout.strip() == "passgen 1.0.1"
assert "密码/口令短语生成" in run(sys.executable, "-m", "passgen", "--help").stdout

result = run(str(executable), "16", "--no-symbols", "-A")
password = result.stdout.strip()
assert len(password) == 16
assert all(char not in "0Oo1lI" for char in password)
assert not any(char in SYMBOLS for char in password)
assert any(char in LOWER for char in password)
assert any(char in UPPER for char in password)
assert any(char in DIGITS for char in password)
assert "熵估算:" in result.stderr

result = run(str(executable), "4")
assert "熵估算:22 比特" in result.stderr
result = run(str(executable), "32", "--count", "3")
assert len(result.stdout.splitlines()) == 3
assert all(len(line) == 32 for line in result.stdout.splitlines())

result = run(str(executable), "--phrase", "5", "--capitalize")
words = result.stdout.strip().split("-")
assert len(words) == 5
assert all(word.lower() in WORDS for word in words)
assert all(word[0].isupper() for word in words)
assert "熵估算:40 比特" in result.stderr
for count in ("0", "-1"):
    result = run(str(executable), "--phrase", "5", "--count", count,
                 expected=1)
    assert result.stdout == ""
    assert "--count 必须为正整数" in result.stderr

rng = random.Random(20261129)
assert generate_password(20, rng=rng) == generate_password(
    20, rng=random.Random(20261129),
)
assert generate_passphrase(5, rng=random.Random(20261129)) == generate_passphrase(
    5, rng=random.Random(20261129),
)
assert round(password_strength_bits(4), 3) == 21.893

print("passgen installed smoke: OK")
