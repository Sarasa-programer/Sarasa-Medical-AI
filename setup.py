from setuptools import setup, find_packages

setup(
    name='sarasa_medical_ai',
    version='0.0.1',
    description='SARASA Medical AI Platform',
    author='Ali Karimian',
    packages=find_packages('src'),
    package_dir={'': 'src'},
    python_requires='>=3.10',
    install_requires=[
        'fastapi>=0.100',
        'uvicorn[standard]>=0.22',
        'pydantic>=1.10',
    ],
)
