from setuptools import setup

setup(
    name="iddfs-generator-vikas",
    version="0.1",
    py_modules=["generator"],
    entry_points={
        'console_scripts': [
            'generate-iddfs=generator:generate_iddfs',
        ],
    },
    author="Vikas Singh",
    description="Generates IDDFS Python code",
)