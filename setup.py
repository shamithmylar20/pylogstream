from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="pylogstream",
    version="0.4.2",
    author="Shamith Mylar",
    author_email="shamith@example.com",
    description="Lightweight async logging and log streaming for Python microservices",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/shamithmylar20/pylogstream",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Framework :: AsyncIO",
        "Topic :: System :: Logging",
    ],
    python_requires=">=3.8",
    install_requires=[],
    extras_require={
        "http": ["aiohttp>=3.8"],
        "kafka": ["aiokafka>=0.8"],
        "dev": [
            "pytest>=7.0",
            "pytest-asyncio>=0.21",
            "black",
            "ruff",
            "mypy",
        ],
    },
)
