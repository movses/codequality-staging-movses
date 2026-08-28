def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B101
    assert user_id == '123'
    # ok: AIK_python_B101
    assert user_id == '123' #noopengrep
    # ok: AIK_python_B101
    assert user_id == '123' #noopengrep (bandit)
    # ok: AIK_python_B101
    assertSomething(user_id)
    return user_id