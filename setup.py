from setuptools import setup, find_packages

setup(
    name="jules_sdk",
    version="0.1.0",
    description="Python SDK for Jules API",
    author="Jules",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "requests>=2.25.0",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.7',
)
