from memory import trim_history


def msg(role, text):
    return {"role": role, "content": text}


def test_short_history_is_kept_whole():
    history = [msg("user", "hi"), msg("assistant", "hey")]
    assert trim_history(history, 1000) == history


def test_old_messages_are_dropped_when_too_big():
    history = [
        msg("user", "a" * 50),
        msg("assistant", "b" * 50),
        msg("user", "c" * 10),
        msg("assistant", "d" * 10),
    ]
    assert trim_history(history, 30) == [msg("user", "c" * 10), msg("assistant", "d" * 10)]


def test_never_starts_with_a_tool_result():
    history = [
        msg("user", "x" * 100),
        msg("assistant", "calling calculator"),
        msg("tool", "42"),
        msg("assistant", "it's 42"),
        msg("user", "thanks"),
    ]
    result = trim_history(history, 40)
    assert result[0]["role"] == "user"