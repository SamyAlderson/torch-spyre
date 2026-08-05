import os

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
        print(f"Error configuring pytest: {e}")