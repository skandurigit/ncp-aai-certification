#!/usr/bin/env python3
"""
Guided setup for the RAG Evaluation Course.

Checks this machine (OS, Python, CPU, memory, disk, network, ...), shows exactly
what it will do, and configures the environment only after you approve.

Uses only the Python standard library, so it runs on a fresh machine with any
Python 3.8+ interpreter on Linux, macOS, Windows, or WSL.

Usage:
    python setup_course.py                # check, show plan, ask, then set up
    python setup_course.py --check        # only run the checks, change nothing
    python setup_course.py --yes          # approve automatically (CI / scripted installs)
    python setup_course.py --python /usr/bin/python3.12   # build .venv with a specific Python
"""

import argparse
import ctypes
import getpass
import os
import platform
import shutil
import subprocess
import sys
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, List, Optional

ROOT = Path(__file__).resolve().parent
VENV = ROOT / ".venv"
ENV_FILE = ROOT / ".env"
ENV_EXAMPLE = ROOT / ".env.example"
KEY_PLACEHOLDER = "your_api_key_here"

MIN_PYTHON = (3, 10)
TESTED_PYTHON_MAX = (3, 12)
MIN_DISK_GB, RECOMMENDED_DISK_GB = 3, 5      # full install is ~1.5 GB plus pip cache
MIN_RAM_GB, RECOMMENDED_RAM_GB = 8, 16
KERNEL_NAME = "rag-course"

# ---------------------------------------------------------------------------
# Output helpers
# ---------------------------------------------------------------------------

if os.name == "nt":
    os.system("")  # enables ANSI colors in Windows 10+ terminals
_COLOR = sys.stdout.isatty() and os.environ.get("NO_COLOR") is None


def _c(code: str, text: str) -> str:
    return f"\033[{code}m{text}\033[0m" if _COLOR else text


OK, WARN, FAIL = _c("92", "✓"), _c("93", "!"), _c("91", "✗")


def heading(text: str) -> None:
    print(f"\n{_c('1', text)}\n{'─' * len(text)}")


# ---------------------------------------------------------------------------
# System checks
# ---------------------------------------------------------------------------

@dataclass
class Check:
    name: str
    status: str  # "ok" | "warn" | "fail"
    detail: str
    fix: str = ""


def _run(cmd: List[str], timeout: int = 20) -> Optional[str]:
    """Run a command and return stdout, or None if it fails."""
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return out.stdout.strip() if out.returncode == 0 else None
    except (OSError, subprocess.SubprocessError):
        return None


def _is_wsl() -> bool:
    try:
        return "microsoft" in Path("/proc/version").read_text().lower()
    except OSError:
        return False


def _total_ram_gb() -> Optional[float]:
    system = platform.system()
    try:
        if system == "Linux":
            for line in Path("/proc/meminfo").read_text().splitlines():
                if line.startswith("MemTotal:"):
                    return int(line.split()[1]) / 1024 ** 2
        elif system == "Darwin":
            out = _run(["sysctl", "-n", "hw.memsize"])
            return int(out) / 1024 ** 3 if out else None
        elif system == "Windows":
            class MemoryStatus(ctypes.Structure):
                _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                            ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                            ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                            ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                            ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]
            status = MemoryStatus()
            status.dwLength = ctypes.sizeof(MemoryStatus)
            ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status))
            return status.ullTotalPhys / 1024 ** 3
    except (OSError, ValueError, AttributeError):
        pass
    return None


def _python_version(python: str) -> Optional[tuple]:
    out = _run([python, "-c", "import sys; print(*sys.version_info[:3])"])
    return tuple(int(x) for x in out.split()) if out else None


def _find_supported_pythons() -> List[str]:
    found = []
    for minor in range(TESTED_PYTHON_MAX[1], MIN_PYTHON[1] - 1, -1):
        for name in (f"python3.{minor}", f"python3{minor}"):
            path = shutil.which(name)
            if path and path not in found:
                found.append(path)
    if os.name == "nt" and shutil.which("py"):
        for minor in range(TESTED_PYTHON_MAX[1], MIN_PYTHON[1] - 1, -1):
            out = _run(["py", f"-3.{minor}", "-c", "import sys; print(sys.executable)"])
            if out:
                found.append(out)
    return found


def _reachable(url: str) -> bool:
    try:
        request = urllib.request.Request(url, headers={"User-Agent": "rag-course-setup"})
        with urllib.request.urlopen(request, timeout=8):
            return True
    except Exception:
        return False


def venv_python(venv: Path = VENV) -> Path:
    return venv / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def read_api_key() -> Optional[str]:
    if not ENV_FILE.exists():
        return None
    for line in ENV_FILE.read_text().splitlines():
        if line.strip().startswith("NVIDIA_API_KEY="):
            value = line.split("=", 1)[1].strip().strip('"').strip("'")
            return value if value and value != KEY_PLACEHOLDER else None
    return None


def run_checks(python: str) -> List[Check]:
    checks: List[Check] = []

    # Operating system
    system = platform.system()
    os_name = {"Darwin": "macOS", "Windows": "Windows", "Linux": "Linux"}.get(system, system)
    release = platform.mac_ver()[0] if system == "Darwin" else platform.release()
    detail = f"{os_name} {release} ({platform.machine()})" + (", running under WSL" if _is_wsl() else "")
    supported = system in ("Linux", "Darwin", "Windows")
    checks.append(Check("Operating system", "ok" if supported else "warn", detail,
                        "" if supported else "Untested OS; Linux, macOS, and Windows are supported."))

    # Python used to build the virtual environment
    version = _python_version(python)
    if version is None:
        checks.append(Check("Python", "fail", f"Cannot run {python}", "Pass a working interpreter with --python."))
    else:
        v = ".".join(map(str, version))
        if version[:2] < MIN_PYTHON:
            alternatives = _find_supported_pythons()
            fix = (f"Re-run with: python setup_course.py --python {alternatives[0]}" if alternatives
                   else "Install Python 3.11 or 3.12 from https://www.python.org/downloads/")
            checks.append(Check("Python", "fail", f"{v} at {python} (3.10+ required)", fix))
        elif version[:2] > TESTED_PYTHON_MAX:
            checks.append(Check("Python", "warn", f"{v} at {python}",
                                "Newer than tested (3.10-3.12); some packages may lack wheels. "
                                "Use --python with 3.11 or 3.12 if installation fails."))
        else:
            checks.append(Check("Python", "ok", f"{v} at {python}"))

        has_venv = _run([python, "-c", "import venv, ensurepip"]) is not None
        checks.append(Check("venv / pip support", "ok" if has_venv else "fail",
                            "available" if has_venv else "the venv or ensurepip module is missing",
                            "" if has_venv else "On Debian/Ubuntu: sudo apt install python3-venv"))

    # Hardware
    cores = os.cpu_count() or 0
    checks.append(Check("CPU", "ok" if cores >= 4 else "warn",
                        f"{cores} logical cores, {platform.processor() or platform.machine()}",
                        "" if cores >= 4 else "4+ cores recommended; setup will still work, just slower."))

    ram = _total_ram_gb()
    if ram is None:
        checks.append(Check("Memory", "warn", "could not detect", f"{MIN_RAM_GB} GB minimum, {RECOMMENDED_RAM_GB} GB recommended."))
    else:
        status = "ok" if ram >= MIN_RAM_GB else "warn"
        note = "" if ram >= RECOMMENDED_RAM_GB else f" ({RECOMMENDED_RAM_GB} GB recommended)"
        checks.append(Check("Memory", status, f"{ram:.1f} GB{note}",
                            "" if status == "ok" else f"Below the {MIN_RAM_GB} GB minimum; notebooks may run out of memory."))

    free_gb = shutil.disk_usage(ROOT).free / 1024 ** 3
    disk_status = "ok" if free_gb >= RECOMMENDED_DISK_GB else "warn" if free_gb >= MIN_DISK_GB else "fail"
    checks.append(Check("Free disk space", disk_status, f"{free_gb:.0f} GB free in {ROOT}",
                        "" if disk_status == "ok" else f"The install needs about {MIN_DISK_GB} GB "
                                                       f"({RECOMMENDED_DISK_GB} GB recommended)."))

    gpu = _run(["nvidia-smi", "--query-gpu=name", "--format=csv,noheader"]) if shutil.which("nvidia-smi") else None
    checks.append(Check("GPU", "ok", gpu.splitlines()[0] if gpu else "none detected (not required)"))

    # Tools and network
    git = _run(["git", "--version"]) if shutil.which("git") else None
    checks.append(Check("Git", "ok" if git else "warn", git or "not found",
                        "" if git else "Optional; needed only to pull course updates."))

    pypi = _reachable("https://pypi.org/simple/pip/")
    checks.append(Check("Internet: PyPI", "ok" if pypi else "fail",
                        "reachable" if pypi else "unreachable",
                        "" if pypi else "Package installation needs access to pypi.org (check proxy/firewall)."))
    nvidia = _reachable("https://integrate.api.nvidia.com/v1/models")
    checks.append(Check("Internet: NVIDIA API", "ok" if nvidia else "warn",
                        "reachable" if nvidia else "unreachable",
                        "" if nvidia else "Notebooks run offline, but the API check will fail."))

    # Current project state
    if venv_python().exists():
        existing = _python_version(str(venv_python()))
        ok = existing is not None and existing[:2] >= MIN_PYTHON
        checks.append(Check("Existing .venv", "ok" if ok else "fail",
                            f"Python {'.'.join(map(str, existing))}, will be reused" if ok else "broken or too old",
                            "" if ok else f"Delete {VENV} and re-run setup."))
    else:
        checks.append(Check("Existing .venv", "ok", "none, will be created"))

    key = read_api_key()
    checks.append(Check("NVIDIA API key", "ok" if key else "warn",
                        "set in .env" if key else "not set",
                        "" if key else "You'll be asked for it during setup (get one at https://build.nvidia.com)."))
    return checks


def print_checks(checks: List[Check]) -> None:
    heading("1. System check")
    width = max(len(c.name) for c in checks)
    for c in checks:
        icon = {"ok": OK, "warn": WARN, "fail": FAIL}[c.status]
        print(f"  {icon} {c.name:<{width}}  {c.detail}")
        if c.fix:
            print(f"    {' ' * width}  → {c.fix}")


# ---------------------------------------------------------------------------
# Setup steps
# ---------------------------------------------------------------------------

@dataclass
class Step:
    title: str
    detail: str
    action: Callable[[], bool]
    required: bool = True


def stream(cmd: List[str]) -> bool:
    print(_c("2", "    $ " + " ".join(str(c) for c in cmd)))
    return subprocess.run([str(c) for c in cmd], cwd=ROOT).returncode == 0


def configure_env_file(interactive: bool) -> bool:
    if not ENV_FILE.exists():
        shutil.copyfile(ENV_EXAMPLE, ENV_FILE)
        print(f"    Created .env from .env.example")
    if read_api_key():
        print("    NVIDIA_API_KEY already set; keeping it")
        return True

    key = os.environ.get("NVIDIA_API_KEY", "").strip()
    if not key and interactive:
        print("    Get a free key at https://build.nvidia.com (press Enter to skip for now)")
        key = getpass.getpass("    NVIDIA API key (input hidden): ").strip()
    if not key:
        print(f"    {WARN} No key provided. Add NVIDIA_API_KEY to .env later; notebooks still run offline.")
        return True
    if not key.startswith("nvapi-"):
        print(f"    {WARN} Key doesn't start with 'nvapi-'; saving it anyway")

    lines = ENV_FILE.read_text().splitlines()
    for i, line in enumerate(lines):
        if line.strip().startswith("NVIDIA_API_KEY="):
            lines[i] = f"NVIDIA_API_KEY={key}"
            break
    else:
        lines.insert(0, f"NVIDIA_API_KEY={key}")
    ENV_FILE.write_text("\n".join(lines) + "\n")
    print("    Saved NVIDIA_API_KEY to .env (git-ignored)")
    return True


def build_plan(python: str, interactive: bool) -> List[Step]:
    py = venv_python()
    venv_exists = py.exists()
    return [
        Step("Create virtual environment" if not venv_exists else "Reuse virtual environment",
             f"{VENV}" + ("" if venv_exists else f" (using {python})"),
             (lambda: True) if venv_exists else (lambda: stream([python, "-m", "venv", VENV]))),
        Step("Upgrade pip", "inside .venv",
             lambda: stream([py, "-m", "pip", "install", "--upgrade", "pip"])),
        Step("Install course package and dependencies", "about 1.5 GB, several minutes",
             lambda: stream([py, "-m", "pip", "install", "-e", "."])),
        Step("Configure .env", "create from .env.example; ask for your NVIDIA API key if not set",
             lambda: configure_env_file(interactive)),
        Step("Generate sample datasets", "datasets/usc_course_catalog.csv, datasets/amnesty_qa.json",
             lambda: stream([py, "scripts/preload_datasets.py"])),
        Step("Register Jupyter kernel", f"'{KERNEL_NAME}' for your user account (outside this folder)",
             lambda: stream([py, "-m", "ipykernel", "install", "--user", f"--name={KERNEL_NAME}",
                             "--display-name=RAG Evaluation Course"]),
             required=False),
        Step("Validate the environment", "scripts/validate_environment.py (packages, API key, datasets, tests)",
             lambda: stream([py, "scripts/validate_environment.py"]),
             required=False),
    ]


def print_plan(plan: List[Step]) -> None:
    heading("2. Setup plan")
    print("  Nothing has been changed yet. Approving will:\n")
    for i, step in enumerate(plan, 1):
        optional = "" if step.required else _c("2", " (optional)")
        print(f"  {i}. {step.title}{optional}\n     {_c('2', step.detail)}")
    print("\n  All changes stay inside this folder, except the Jupyter kernel registration.")


def confirm(prompt: str) -> bool:
    try:
        return input(f"\n{prompt} [y/N] ").strip().lower() in ("y", "yes")
    except EOFError:
        return False


def execute(plan: List[Step]) -> bool:
    heading("3. Setting up")
    results = []
    for i, step in enumerate(plan, 1):
        print(f"\n  [{i}/{len(plan)}] {_c('1', step.title)}")
        ok = step.action()
        results.append((step, ok))
        if not ok and step.required:
            print(f"\n  {FAIL} '{step.title}' failed; stopping. Fix the error above and re-run setup "
                  f"(completed steps are skipped or fast to redo).")
            return False

    heading("Summary")
    for step, ok in results:
        print(f"  {OK if ok else WARN} {step.title}")
    return all(ok for _, ok in results)


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> int:
    parser = argparse.ArgumentParser(description="Guided setup for the RAG Evaluation Course.")
    parser.add_argument("--check", action="store_true", help="only run the system check; change nothing")
    parser.add_argument("--yes", "-y", action="store_true",
                        help="approve the plan without asking (reads NVIDIA_API_KEY from the environment)")
    parser.add_argument("--python", default=sys.executable,
                        help="Python interpreter used to create .venv (default: the one running this script)")
    args = parser.parse_args()
    os.chdir(ROOT)

    print(_c("1", "RAG Evaluation Course - Guided Setup"))
    checks = run_checks(args.python)
    print_checks(checks)

    failures = [c for c in checks if c.status == "fail"]
    if failures:
        print(f"\n{FAIL} {len(failures)} check(s) failed. Fix them (see → above) and re-run.")
        return 1
    warnings = sum(c.status == "warn" for c in checks)
    print(f"\n{OK} Ready to set up" + (f" ({warnings} warning(s) above)" if warnings else ""))
    if args.check:
        return 0

    interactive = not args.yes and sys.stdin.isatty()
    plan = build_plan(args.python, interactive)
    print_plan(plan)
    if not args.yes and not confirm("Proceed with setup?"):
        print("Setup cancelled. Nothing was changed.")
        return 2

    success = execute(plan)
    activate = r".venv\Scripts\activate" if os.name == "nt" else "source .venv/bin/activate"
    print(f"""
{_c('1', 'Next steps')}
  1. Activate the environment:  {activate}
  2. Open the course:           course/README.md
  3. Start with the mind map:  course/module_1_evolution_of_search_to_rag/mind_map.png
""")
    return 0 if success else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\nSetup interrupted.")
        sys.exit(130)
