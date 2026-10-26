from safety import is_allowed


def test_auto_tool_is_allowed():
    assert is_allowed("evaluate", {}) == True


def test_unknown_tool_is_denied():
    assert is_allowed("delete_everything", {}) == False