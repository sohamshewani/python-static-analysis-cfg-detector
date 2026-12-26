```python
from setuptools import setup, find_packages

setup(
    name='python-static-analysis-cfg-detector',
    version='0.1.0',
    packages=find_packages('src'),
    package_dir={'': 'src'},
    install_requires=[],
    entry_points={'console_scripts': ['cfg_detector=scripts.run_tests:main']},
)
```
