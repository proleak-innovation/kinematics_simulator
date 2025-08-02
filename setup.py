"""
Setup script for Kinematics Simulator Library
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="kinematics-simulator",
    version="1.7.2",
    author="Proleak Innovation",
    author_email="center@proleakinnovation.com",
    description="A comprehensive physics simulation library for 1D kinematics with constant acceleration",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/proleak-innovation/kinematics_simulator",
    packages=find_packages(),
    py_modules=["kinematics"],
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Education",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Physics",
        "Topic :: Education",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
    install_requires=[
        "numpy>=1.18.0",
        "matplotlib>=3.1.0",
    ],
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-cov>=2.10",
            "black>=21.0",
            "flake8>=3.8",
            "mypy>=0.800",
        ],
        "docs": [
            "sphinx>=3.0",
            "sphinx-rtd-theme>=0.5",
        ],
    },
    keywords="physics kinematics simulation education science",
    project_urls={
        "Bug Reports": "https://github.com/proleak-innovation/kinematics_simulator/issues",
        "Source": "https://github.com/proleak-innovation/kinematics_simulator",
        "Documentation": "https://github.com/proleak-innovation/kinematics_simulator#readme",
    },
)