import subprocess
import sys

BENCHMARKS = (
    ("short escape", '"<strong>Hello, World!</strong>"'),
    ("long escape", '"Hello, World!" * 1000'),
    ("short plain", '"Hello, World!"'),
    ("long plain", '"Hello, World!" * 1000'),
    ("long suffix", '"<strong>Hello, World!</strong>" + "x" * 100_000'),
)


for name, value in BENCHMARKS:
    for mod in "native", "speedups":
        benchmark_name = f"{name} ({mod})"

        try:
            subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "pyperf",
                    "timeit",
                    "--name",
                    benchmark_name,
                    "-s",
                    (
                        "import markupsafe\n"
                        f"from markupsafe._{mod} import _escape_inner\n"
                        "markupsafe._escape_inner = _escape_inner\n"
                        "from markupsafe import escape\n"
                        f"s = {value}"
                    ),
                    "escape(s)",
                ],
                check=True,
            )
        except subprocess.CalledProcessError as e:
            raise SystemExit(
                f"Benchmark {benchmark_name!r} failed with exit code {e.returncode}."
            ) from e
