from mcp_servers.calculator_server import evaluate


def test_basic_maths():
    assert evaluate("2 + 2") == '4'


def test_percent():
    assert evaluate("2400 * 17.5 / 100") == '420.0'


def test_divide_by_zero_is_an_error_not_a_crash():
    assert evaluate("5 / 0").startswith("Error")


def test_cannot_run_python_code():
    assert evaluate("__import__('os').system('dir')").startswith("Error")