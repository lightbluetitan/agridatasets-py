from setuptools import setup, find_packages
import os

# Read the contents of README.md
this_directory = os.path.abspath(os.path.dirname(__file__))
with open(os.path.join(this_directory, "README.md"), encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="agridatasets",
    version="0.1.0",
    author="Renzo Caceres Rossi",
    author_email="arenzocaceresrossi@gmail.com",
    description=(
        "A curated collection of agricultural, agronomic, and livestock datasets for "
        "data analysis, statistical modeling, and machine learning research. "
        "Includes crop yield trials, soil Munsell mineral classifications, field uniformity experiments, "
        "forestry genetics, plant disease infestations, pesticide efficacy, biological pest controls, "
        "dairy cattle and broiler chicken development tracking, and more from curated R packages on CRAN."
    ),
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/lightbluetitan/agridatasets-py",
    project_urls={
        "Bug Tracker": "https://github.com/lightbluetitan/agridatasets-py/issues",
        "Documentation": "https://github.com/lightbluetitan/agridatasets-py",
        "Source Code": "https://github.com/lightbluetitan/agridatasets-py",
    },
    packages=find_packages(),
    include_package_data=True,
    package_data={
        "agridatasets": [
            "data/*.csv",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",

        # Audience
        "Intended Audience :: Developers",
        "Intended Audience :: Education",
        "Intended Audience :: Science/Research",

        # License
        "License :: OSI Approved :: MIT License",

        # Topics
        "Topic :: Scientific/Engineering :: Agriculture",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Scientific/Engineering :: Information Analysis",
        "Topic :: Scientific/Engineering :: Mathematics",
        "Topic :: Software Development :: Libraries :: Python Modules",

        # Python Versions
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",

        # OS
        "Operating System :: OS Independent",

        # Language
        "Natural Language :: English",
    ],
    keywords=[
        "agriculture", "agronomy", "datasets", "crop yield", "soil science",
        "forestry", "horticulture", "plant pathology", "entomology", "livestock",
        "animal science", "pesticides", "uniform trials", "split plot", "latin square",
        "experimental design", "munsell color", "data science", "statistics",
        "research", "open science", "open data", "agricultural statistics",
    ],
    python_requires=">=3.8",
    install_requires=[
        "pandas>=1.5,<3.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0",
            "pytest-cov",
            "black",
            "flake8",
            "mypy",
        ],
        "docs": [
            "mkdocs",
            "mkdocs-material",
        ],
    },
    license="MIT",
    zip_safe=False,
)