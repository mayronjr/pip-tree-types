# setup.py
from setuptools import setup, find_packages

setup(
    name="tree_types",
    version="0.1.0",
    author="Mayron Moura Soares Junior",
    license="MIT",
    author_email="mayronjunior5@gmail.com",
    description="A Class that computes the types of elements in a Object",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/mayronjr/tree-types",
    packages=find_packages(),
    install_requires=[],
    entry_points={},
    # python_requires=">=3.9",
    # classifiers=[
    #     "Programming Language :: Python :: 3.9",
    #     "Programming Language :: Python :: 3.10",
    #     "Programming Language :: Python :: 3.11",
    #     "Programming Language :: Python :: 3.12",
    #     "Programming Language :: Python :: 3.13",
    #     "License :: OSI Approved :: MIT License",  # or other license
    #     "Operating System :: OS Independent",
    # ],
)
