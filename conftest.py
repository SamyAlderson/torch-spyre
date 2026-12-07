"""conftest.py - Module by Samy Alderson.

import os
import logging

# Set up logging to catch any unexpected errors
logging.basicConfig(level=logging.ERROR)

def pytest_addoption(parser):
    parser.addoption(
        "--cpu-compile",
        action="store_true",
        default=False,
        help="enable cpu compile comparisons"
    )


def pytest_configure(config):
    try:
        compile_enabled = config.getoption("--cpu-compile", default=False)
        if compile_enabled:
            os.environ["TEST_COMPARE_CPU_COMPILE"] = "True"
        else:
            os.environ.pop("TEST_COMPARE_CPU_COMPILE", None)
    except Exception as e:
        logging.error(f"Error configuring pytest: {e}")
        raise