"""Packaging metadata for the AI-Assisted Digital Inclusion Audit Toolchain."""

from setuptools import setup

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="ai-assisted-digital-inclusion-audit-toolchain",
    version="1.0.0",
    author="Curtis L. Gittens, Jens-Martin Loebel",
    description=(
        "Research toolchain for auditing older-adult digital inclusion across "
        "government websites and Instagram"
    ),
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/jmloebel/ai-assisted-digital-inclusion-audit-toolchain",
    license="MIT",
    packages=[],
    py_modules=[],
    scripts=[
        "bb-scrape.py",
        "dir_to_json.py",
        "ocr_images.py",
        "process-videos.sh",
    ],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Scientific/Engineering :: Information Analysis",
        "Topic :: Sociology",
    ],
    python_requires=">=3.10",
    install_requires=[
        "requests>=2.28.0",
        "ocrmac>=0.3.0; sys_platform == 'darwin'",
    ],
    extras_require={
        "dev": [
            "pytest>=6.0",
            "black>=21.0",
            "flake8>=3.9",
        ]
    },
    project_urls={
        "Paper DOI": "https://doi.org/10.1007/978-3-032-30421-6_5",
        "Source": "https://github.com/jmloebel/ai-assisted-digital-inclusion-audit-toolchain",
    },
)
