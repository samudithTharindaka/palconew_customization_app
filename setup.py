from setuptools import setup, find_packages

with open("requirements.txt") as f:
    install_requires = f.read().strip().split("\n")

# get version from __version__ variable in palconew_customization_app/__init__.py
from palconew_customization_app import __version__ as version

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

