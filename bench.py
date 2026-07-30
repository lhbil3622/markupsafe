import subprocess
import sys

BENCHMARKS = (
    ("short escape", '"<strong>Hello, World!</strong>"'),
    ("long escape", '"Hello, World!" * 1000'),
    ("short plain", '"Hello, World!"'),
    ("long plain", '"Hello, World!" * 1000'),
    ("long suffix", '"<strong>Hello, World!</strong>" + "x" * 100_000'),
)

IMPLEMENTATIONS = ("native", "speedups")


def run_benchmark(name, source, implementation):
    print(f"\n{name} ({implementation})", flush=True)

    setup = (
        "import markupsafe\n"
        f"from markupsafe._{implementation} import _escape_inner\n"
        "markupsafe._escape_inner = _escape_inner\n"
        "from markupsafe import escape\n"
        f"s = {source}"
    )

    subprocess.run(
        [
            sys.executable,
            "-m",
            "pyperf",
            "timeit",
            "--name",
            f"{name} {implementation}",
            "-s",
            setup,
            "escape(s)",
        ]
    )


for name, source in BENCHMARKS:
    for implementation in IMPLEMENTATIONS:
        run_benchmark(name, source, implementation)
