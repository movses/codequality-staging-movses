
def create_database_admin_agent():
    # ok: AIK_python_langchain_commit_hash
    prompt_template = hub.pull("langchain-ai/sql-agent-system-prompt:31156d5f")
    assert len(prompt_template.messages) == 1
    # ruleid: AIK_python_langchain_commit_hash
    prompt_template = hub.pull("langchain-ai/sql-agent-system-prompt")
    assert len(prompt_template.messages) == 1
    # ok: AIK_python_langchain_commit_hash
    prompt_template = hub.pull("something/else")
    assert len(prompt_template.messages) == 1
    # ok: AIK_python_langchain_commit_hash
    prompt_template = hub.pull("something/else:31156d5f")
    assert len(prompt_template.messages) == 1

