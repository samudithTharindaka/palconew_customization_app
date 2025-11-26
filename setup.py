from setuptools import setup, find_packages
import re
import ast

with open("requirements.txt") as f:
    install_requires = f.read().strip().split("\n")

# get version from __version__ variable in palconew_customization_app/__init__.py
_version_re = re.compile(r"__version__\s+=\s+(.*)")

with open("palconew_customization_app/__init__.py", "rb") as f:
    version = str(
        ast.literal_eval(_version_re.search(f.read().decode("utf-8")).group(1))
    )

setup(
    name="palconew_customization_app",
    version=version,
    description="Custom fields and customizations for Palconew ERP",
    author="Palconew",
    author_email="info@palconew.com",
    packages=find_packages(),
    zip_safe=False,
    include_package_data=True,
    install_requires=install_requires
)

