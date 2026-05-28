#!/usr/bin/env python
from setuptools import setup, find_packages

with open("README.md", "r") as f:
    long_description = f.read()

setup(name="cyclus-sc",
      version='0.1.0',
      description='Tool to check if all prototypes in a cyclus simulation have been deployed by NullInst',
      long_description=long_description,
      long_description_content_type="text/markdown",
      author='Katie Mummah',
      author_email='katiemummah@gmail.com',
      packages=find_packages(),
      package_dir={'': '.'},
      install_requires=['xmltodict'],
      entry_points={
          'console_scripts' : ['cyclus-sc = src.schema_checker:main']
      })