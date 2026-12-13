#!/usr/bin/env python3
"""
NVIDIA RAG Certification Learning Package - Environment Setup Script

This script automates the setup of the Python environment for the NCP-AAI
(NVIDIA-Certified Professional: Agentic AI) certification learning package.

Features:
- Creates conda or venv virtual environment
- Installs all dependencies from requirements.txt
- Configures Jupyter kernel
- Validates installation
- Sets up .env file from template

Usage:
    python setup_env.py [--conda] [--env-name NAME] [--python-version VERSION] [--skip-validation]
"""

import argparse
import os
import sys
import subprocess
import platform
import shutil
import venv
from pathlib import Path
from typing import List, Optional, Tuple


class Colors:
    """ANSI color codes for terminal output."""
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'

    @classmethod
    def disable(cls):
        """Disable colors (for non-TTY output)."""
        cls.GREEN = cls.RED = cls.YELLOW = cls.BLUE = ''
        cls.MAGENTA = cls.CYAN = cls.WHITE = cls.BOLD = cls.UNDERLINE = cls.END = ''


def print_header(text: str) -> None:
    """Print a formatted header."""
    print(f"\n{Colors.BLUE}{Colors.BOLD}{'='*60}{Colors.END}")
    print(f"{Colors.BLUE}{Colors.BOLD}{text.center(60)}{Colors.END}")
    print(f"{Colors.BLUE}{Colors.BOLD}{'='*60}{Colors.END}\n")


def print_step(text: str) -> None:
    """Print a step message."""
    print(f"{Colors.CYAN}▶ {text}{Colors.END}")


def print_success(text: str) -> None:
    """Print a success message."""
    print(f"{Colors.GREEN}✅ {text}{Colors.END}")


def print_warning(text: str) -> None:
    """Print a warning message."""
    print(f"{Colors.YELLOW}⚠️  {text}{Colors.END}")


def print_error(text: str) -> None:
    """Print an error message."""
    print(f"{Colors.RED}❌ {text}{Colors.END}")


def print_info(text: str) -> None:
    """Print an info message."""
    print(f"{Colors.MAGENTA}ℹ️  {text}{Colors.END}")


def run_command(
    cmd: List[str],
    cwd: Optional[Path] = None,
    capture_output: bool = True,
    check: bool = True
) -> Tuple[bool, str, str]:
    """
    Run a shell command and return success status, stdout, stderr.
    
    Args:
        cmd: Command and arguments as list
        cwd: Working directory
        capture_output: Whether to capture stdout/stderr
        check: Whether to raise on non-zero exit
    
    Returns:
        Tuple of (success, stdout, stderr)
    """
    try:
        result = subprocess.run(
            cmd,
            cwd=cwd,
            capture_output=capture_output,
            text=True,
            check=check
        )
        return True, result.stdout, result.stderr
    except subprocess.CalledProcessError as e:
        return False, e.stdout or "", e.stderr or ""
    except FileNotFoundError:
        return False, "", f"Command not found: {cmd[0]}"
    except Exception as e:
        return False, "", str(e)


def check_python_version(min_version: Tuple[int, int] = (3, 10)) -> bool:
    """Check if Python version meets minimum requirement."""
    current = sys.version_info[:2]
    if current >= min_version:
        print_success(f"Python {current[0]}.{current[1]} meets minimum requirement ({min_version[0]}.{min_version[1]}+)")
        return True
    else:
        print_error(f"Python {current[0]}.{current[1]} is below minimum requirement ({min_version[0]}.{min_version[1]}+)")
        return False


def check_conda_available() -> bool:
    """Check if conda is available."""
    success, _, _ = run_command(["conda", "--version"], check=False)
    return success


def check_venv_available() -> bool:
    """Check if venv module is available."""
    try:
        import venv
        return True
    except ImportError:
        return False


def create_conda_env(env_name: str, python_version: str) -> bool:
    """Create a conda environment."""
    print_step(f"Creating conda environment '{env_name}' with Python {python_version}...")
    
    # Check if environment already exists
    success, stdout, _ = run_command(["conda", "env", "list"], check=False)
    if success and env_name in stdout:
        print_warning(f"Conda environment '{env_name}' already exists")
        response = input("  Recreate? (y/N): ").strip().lower()
        if response != 'y':
            print_info("Using existing environment")
            return True
        # Remove existing
        run_command(["conda", "env", "remove", "-n", env_name, "-y"], check=False)
    
    # Create new environment
    success, stdout, stderr = run_command([
        "conda", "create", "-n", env_name, f"python={python_version}", "-y"
    ], check=False)
    
    if success:
        print_success(f"Conda environment '{env_name}' created successfully")
        return True
    else:
        print_error(f"Failed to create conda environment: {stderr}")
        return False


def create_venv(env_path: Path) -> bool:
    """Create a virtual environment using venv."""
    print_step(f"Creating virtual environment at '{env_path}'...")
    
    if env_path.exists():
        print_warning(f"Virtual environment already exists at '{env_path}'")
        response = input("  Recreate? (y/N): ").strip().lower()
        if response != 'y':
            print_info("Using existing environment")
            return True
        shutil.rmtree(env_path)
    
    try:
        venv.create(env_path, with_pip=True)
        print_success(f"Virtual environment created at '{env_path}'")
        return True
    except Exception as e:
        print_error(f"Failed to create virtual environment: {e}")
        return False


def get_env_python(env_name: str, use_conda: bool, env_path: Path) -> str:
    """Get the Python executable path for the environment."""
    if use_conda:
        # Get conda environment path
        success, stdout, _ = run_command(["conda", "env", "list", "--json"], check=False)
        if success:
            import json
            try:
                envs = json.loads(stdout).get("envs", [])
                for env in envs:
                    if env.endswith(env_name) or Path(env).name == env_name:
                        if platform.system() == "Windows":
                            return str(Path(env) / "python.exe")
                        else:
                            return str(Path(env) / "bin" / "python")
            except json.JSONDecodeError:
                pass
        # Fallback
        if platform.system() == "Windows":
            return f"conda run -n {env_name} python"
        else:
            return f"conda run -n {env_name} python"
    else:
        if platform.system() == "Windows":
            return str(env_path / "Scripts" / "python.exe")
        else:
            return str(env_path / "bin" / "python")


def get_env_pip(env_name: str, use_conda: bool, env_path: Path) -> List[str]:
    """Get the pip command for the environment."""
    python = get_env_python(env_name, use_conda, env_path)
    if python.startswith("conda run"):
        return python.split() + ["-m", "pip"]
    return [python, "-m", "pip"]


def install_packages(pip_cmd: List[str], requirements_file: Path, upgrade_pip: bool = True) -> bool:
    """Install packages from requirements.txt."""
    print_step("Upgrading pip...")
    run_command(pip_cmd + ["install", "--upgrade", "pip", "setuptools", "wheel"], check=False)
    
    print_step(f"Installing packages from {requirements_file}...")
    print_info("This may take several minutes...")
    
    # Install in batches for better error handling
    with open(requirements_file, 'r') as f:
        lines = f.readlines()
    
    packages = []
    for line in lines:
        line = line.strip()
        if line and not line.startswith('#'):
            # Skip commented optional packages
            if not line.startswith('#'):
                packages.append(line)
    
    # Install all packages at once (faster)
    success, stdout, stderr = run_command(pip_cmd + ["install"] + packages, check=False)
    
    if success:
        print_success("All packages installed successfully")
        return True
    else:
        print_warning("Some packages may have failed. Attempting individual installation...")
        # Try individual installation
        failed = []
        for pkg in packages:
            success, _, err = run_command(pip_cmd + ["install", pkg], check=False)
            if not success:
                failed.append((pkg, err))
        
        if failed:
            print_error(f"{len(failed)} packages failed to install:")
            for pkg, err in failed[:5]:  # Show first 5 errors
                print(f"  - {pkg}: {err[:100]}")
            if len(failed) > 5:
                print(f"  ... and {len(failed) - 5} more")
            return False
        return True


def configure_jupyter_kernel(env_name: str, use_conda: bool, env_path: Path) -> bool:
    """Configure Jupyter kernel for the environment."""
    print_step("Configuring Jupyter kernel...")
    
    python = get_env_python(env_name, use_conda, env_path)
    
    if python.startswith("conda run"):
        # For conda, use conda run
        kernel_cmd = python.split() + ["-m", "ipykernel", "install", "--user", "--name", env_name, "--display-name", f"Python ({env_name})"]
    else:
        kernel_cmd = [python, "-m", "ipykernel", "install", "--user", "--name", env_name, "--display-name", f"Python ({env_name})"]
    
    success, stdout, stderr = run_command(kernel_cmd, check=False)
    
    if success:
        print_success(f"Jupyter kernel '{env_name}' registered")
        return True
    else:
        print_warning(f"Could not register Jupyter kernel: {stderr}")
        print_info("You can manually register later with: python -m ipykernel install --user --name <env_name>")
        return False


def setup_env_file(project_root: Path) -> bool:
    """Set up .env file from template."""
    print_step("Setting up environment configuration...")
    
    env_example = project_root / ".env.example"
    env_file = project_root / ".env"
    
    if env_file.exists():
        print_info(".env file already exists, skipping")
        return True
    
    if env_example.exists():
        shutil.copy2(env_example, env_file)
        print_success("Created .env file from template")
        print_warning("Please edit .env and add your API keys (OPENAI_API_KEY, etc.)")
        return True
    else:
        print_warning(".env.example not found, creating basic .env file")
        env_content = """# NVIDIA RAG Certification Learning Package - Environment Variables

# OpenAI API Key (for LLM access)
OPENAI_API_KEY=your_openai_api_key_here

# LangSmith (optional, for tracing and monitoring)
LANGCHAIN_API_KEY=your_langsmith_key
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=nvidia-rag-certification

# NVIDIA API Keys (if using NVIDIA NIM)
NVIDIA_API_KEY=your_nvidia_key

# Hugging Face (optional, for embedding models)
HUGGINGFACE_API_KEY=your_hf_key
"""
        env_file.write_text(env_content)
        print_success("Created basic .env file")
        print_warning("Please edit .env and add your API keys")
        return True


def validate_installation(env_name: str, use_conda: bool, env_path: Path) -> bool:
    """Validate the installation by importing key packages."""
    print_step("Validating installation...")
    
    python = get_env_python(env_name, use_conda, env_path)
    
    validation_script = """
import sys
modules = [
    ("langchain", "LangChain"),
    ("langchain_community", "LangChain Community"),
    ("langchain_core", "LangChain Core"),
    ("gradio", "Gradio"),
    ("langserve", "LangServe"),
    ("faiss", "FAISS"),
    ("chromadb", "ChromaDB"),
    ("sentence_transformers", "Sentence Transformers"),
    ("hypothesis", "Hypothesis"),
    ("pytest", "Pytest"),
    ("dotenv", "Python-dotenv"),
    ("requests", "Requests"),
    ("numpy", "NumPy"),
    ("pandas", "Pandas"),
    ("sklearn", "Scikit-learn"),
    ("yaml", "PyYAML"),
    ("tqdm", "tqdm"),
]

print("Verifying package imports...")
all_ok = True
for module, name in modules:
    try:
        mod = __import__(module)
        version = getattr(mod, "__version__", "unknown")
        print(f"  ✅ {name}: {version}")
    except ImportError as e:
        print(f"  ❌ {name}: {e}")
        all_ok = False

if all_ok:
    print("\\n✅ All packages verified successfully!")
    sys.exit(0)
else:
    print("\\n❌ Some packages failed verification")
    sys.exit(1)
"""
    
    if python.startswith("conda run"):
        cmd = python.split() + ["-c", validation_script]
    else:
        cmd = [python, "-c", validation_script]
    
    success, stdout, stderr = run_command(cmd, check=False)
    
    print(stdout)
    if stderr:
        print(stderr)
    
    return success


def run_project_validations(env_name: str, use_conda: bool, env_path: Path, project_root: Path) -> bool:
    """Run the project's validation scripts."""
    print_step("Running project validation tests...")
    
    python = get_env_python(env_name, use_conda, env_path)
    
    if python.startswith("conda run"):
        cmd = python.split() + ["tests/run_all_validations.py"]
    else:
        cmd = [python, "tests/run_all_validations.py"]
    
    print_info("Running validations (this may take a minute)...")
    success, stdout, stderr = run_command(cmd, cwd=project_root, check=False)
    
    # Print summary
    if "VALIDATION SUMMARY" in stdout:
        summary_start = stdout.index("VALIDATION SUMMARY")
        print(stdout[summary_start:])
    else:
        print(stdout[-500:] if len(stdout) > 500 else stdout)
    
    if stderr:
        print_warning(f"Validation stderr: {stderr[:200]}")
    
    return success


def print_next_steps(env_name: str, use_conda: bool, project_root: Path) -> None:
    """Print next steps for the user."""
    print_header("SETUP COMPLETE! 🎉")
    
    print(f"""
{Colors.BOLD}Next Steps:{Colors.END}

1. {Colors.CYAN}Activate your environment:{Colors.END}
"""
)
    
    if use_conda:
        print(f"   conda activate {env_name}")
    else:
        if platform.system() == "Windows":
            print(f"   {env_name}\\Scripts\\activate")
        else:
            print(f"   source {env_name}/bin/activate")
    
    print(f"""
2. {Colors.CYAN}Edit .env file with your API keys:{Colors.END}
   nano {project_root}/.env
   # Add your OPENAI_API_KEY, LANGCHAIN_API_KEY, etc.

3. {Colors.CYAN}Start Jupyter Lab:{Colors.END}
   jupyter lab

4. {Colors.CYAN}Begin learning:{Colors.END}
   Navigate to: notebooks/setup/00-environment-setup.ipynb
   Then follow the study plan in STUDY_PLAN.md

{Colors.BOLD}Key Files:{Colors.END}
   📖 README.md                    - Main documentation
   📋 STUDY_PLAN.md                - 3 learning paths (10-12w, 6-8w, 4-5w)
   📊 course-notes/exam-coverage-matrix.md - Exam coverage tracker
   💻 notebooks/                   - 30+ interactive notebooks
   ❓ exam-questions/              - 112 practice questions
   🔬 labs/                        - 5 hands-on projects
   ⚡ quick-reference/             - Exam cheat sheets

{Colors.BOLD}Validation:{Colors.END}
   Run validations anytime: python tests/run_all_validations.py

{Colors.GREEN}Happy learning! Good luck with your NCP-AAI certification! 🎓{Colors.END}
""")


def main():
    """Main entry point."""
    # Disable colors if not in TTY
    if not sys.stdout.isatty():
        Colors.disable()
    
    parser = argparse.ArgumentParser(
        description="Setup environment for NVIDIA NCP-AAI Certification Learning Package",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python setup_env.py                              # Use venv (default)
  python setup_env.py --conda                      # Use conda
  python setup_env.py --env-name myenv             # Custom environment name
  python setup_env.py --skip-validation            # Skip validation tests
  python setup_env.py --with-supplementary         # Include RAG Evaluation Course
        """
    )
    
    parser.add_argument(
        "--conda",
        action="store_true",
        help="Use conda instead of venv (requires conda installed)"
    )
    parser.add_argument(
        "--env-name",
        default="nvidia-rag-cert",
        help="Name of the environment (default: nvidia-rag-cert)"
    )
    parser.add_argument(
        "--python-version",
        default="3.10",
        help="Python version for conda (default: 3.10)"
    )
    parser.add_argument(
        "--skip-validation",
        action="store_true",
        help="Skip running validation tests after installation"
    )
    parser.add_argument(
        "--with-supplementary",
        action="store_true",
        help="Also install supplementary RAG Evaluation Course requirements"
    )
    parser.add_argument(
        "--project-root",
        type=Path,
        default=Path(__file__).parent,
        help="Project root directory (default: script directory)"
    )
    
    args = parser.parse_args()
    
    project_root = args.project_root.resolve()
    requirements_file = project_root / "requirements.txt"
    
    print_header("NVIDIA NCP-AAI Certification Learning Package - Environment Setup")
    print_info(f"Project root: {project_root}")
    print_info(f"Environment name: {args.env_name}")
    print_info(f"Using: {'conda' if args.conda else 'venv'}")
    
    # Check requirements.txt exists
    if not requirements_file.exists():
        print_error(f"requirements.txt not found at {requirements_file}")
        return 1
    
    # Check Python version
    if not check_python_version():
        return 1
    
    # Determine environment method
    use_conda = args.conda
    if use_conda and not check_conda_available():
        print_warning("Conda not found, falling back to venv")
        use_conda = False
    
    if not use_conda and not check_venv_available():
        print_error("venv module not available. Please install python3-venv or use --conda")
        return 1
    
    env_path = project_root / args.env_name
    
    # Create environment
    if use_conda:
        if not create_conda_env(args.env_name, args.python_version):
            return 1
    else:
        if not create_venv(env_path):
            return 1
    
    # Get pip command
    pip_cmd = get_env_pip(args.env_name, use_conda, env_path)
    
    # Install packages
    if not install_packages(pip_cmd, requirements_file):
        print_error("Package installation failed")
        return 1
    
    # Install supplementary course requirements if requested
    if args.with_supplementary:
        supplementary_req = project_root / "supplementary" / "rag-evaluation-course" / "requirements.txt"
        if supplementary_req.exists():
            print_step("Installing supplementary RAG Evaluation Course requirements...")
            if not install_packages(pip_cmd, supplementary_req):
                print_warning("Supplementary requirements installation had issues, but continuing...")
        else:
            print_warning(f"Supplementary requirements not found at {supplementary_req}")
    
    # Configure Jupyter kernel
    configure_jupyter_kernel(args.env_name, use_conda, env_path)
    
    # Setup .env file
    setup_env_file(project_root)
    
    # Validate installation
    if not validate_installation(args.env_name, use_conda, env_path):
        print_warning("Installation validation had issues, but continuing...")
    
    # Run project validations
    if not args.skip_validation:
        run_project_validations(args.env_name, use_conda, env_path, project_root)
    else:
        print_info("Skipping project validations (--skip-validation)")
    
    # Print next steps
    print_next_steps(args.env_name, use_conda, project_root)
    
    return 0


if __name__ == "__main__":
    sys.exit(main())