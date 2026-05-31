# DevToolKit-CLI - Lightweight Terminal AI-Powered Developer Toolkit
# Zero external dependencies, pure Python standard library.

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="devtoolkit-cli",
    version="1.0.0",
    author="DevToolKit Team",
    description="Lightweight Terminal AI-Powered Developer Toolkit - Zero Dependency",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/gitstq/DevToolKit-CLI",
    packages=find_packages(),
    python_requires=">=3.8",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Environment :: Console",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Utilities",
    ],
    entry_points={
        "console_scripts": [
            "devtoolkit=devtoolkit.__main__:main",
        ],
    },
    keywords=["developer-tools", "cli", "toolkit", "json", "base64", "hash", "regex", "color", "tui"],
    project_urls={
        "Bug Reports": "https://github.com/gitstq/DevToolKit-CLI/issues",
        "Source": "https://github.com/gitstq/DevToolKit-CLI",
    },
)
