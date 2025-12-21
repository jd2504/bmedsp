import setuptools

try:
    with open("README.md", "r", encoding="utf-8") as fh:
        long_description = fh.read()
except FileNotFoundError:
    long_description = "A collection of Python scripts and utilities for BME Digital Signal Processing (2025)."

setuptools.setup(
    name="bme-dsp",
    version="0.0.1",
    author="joel deerwester",
    author_email="jdeerwester@gradcenter.cuny.edu",
    description="Various Python tools and functions for biomedical signal processing.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/jd2504/bme-dsp",
    packages=setuptools.find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.7',
    install_requires=[
        "numpy",
        "scipy",
        "matplotlib"
    ],
)
