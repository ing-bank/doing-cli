from pathlib import Path

from setuptools import find_packages, setup

ROOT_DIR = Path(__file__).resolve().parent


def read(rel_path: str) -> str:
    """Read a file relative to repository root."""
    return (ROOT_DIR / rel_path).read_text(encoding="utf-8")


def get_version(rel_path: str) -> str:
    """Read version from a file."""
    for line in read(rel_path).splitlines():
        if line.startswith("__version__"):
            delim = '"' if '"' in line else "'"
            return line.split(delim)[1]
    else:
        raise RuntimeError("Unable to find version string.")


LONG_DESCRIPTION = read("README.md")


base_packages = [
    "Click>=8.1.8",
    "rich>=13.9.4",
    "pyyaml>=6.0.2",
    "timeago>=1.0.16",
    "psutil>=6.0.0",
]
dev = [
    "mkdocs-material>=9.5.30",
    "mkdocs-macros-plugin>=1.0.5",
    "pytest>=8.3.2",
    "pytest-cov>=5.0.0",
    "pytest-mock>=3.14.0",
    "pre-commit>=3.8.0",
    "black>=24.8.0",
    "flake8>=7.1.1",
    "mypy>=1.11.1",
    "isort>=5.13.2",
]

setup(
    name="doing-cli",
    version=get_version("src/doing/__init__.py"),
    packages=find_packages("src"),
    package_dir={"": "src"},
    description="CLI tool to simplify the development workflow on azure devops",
    long_description=LONG_DESCRIPTION,
    long_description_content_type="text/markdown",
    author="ING Bank N.V.",
    author_email="tim.vink@ing.com",
    url="https://github.com/ing-bank/doing-cli",
    install_requires=base_packages,
    extras_require={"all": base_packages + dev},
    entry_points={"console_scripts": ["doing = doing.cli:cli"]},
    python_requires=">=3.10",
    license="MIT",
    classifiers=[
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Programming Language :: Python :: 3.14",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
