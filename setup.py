from setuptools import setup, find_packages

setup(
    name="xpid",
    version="0.1.0",
    description="X-PID - An offline Python Prompt Intrusion Detector",
    author="MATHEUS CORREIA",
    packages=find_packages(),
    entry_points={
        "console_script":[
            "xpid=xpid.cli:run_cli",
        ],
    },
)