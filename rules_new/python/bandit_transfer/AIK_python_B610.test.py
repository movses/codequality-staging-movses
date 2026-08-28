from django.db.models.query import QuerySet

def do_call(input: str) -> str:
    # ruleid: AIK_python_B610
    return QuerySet.extra(input)

def do_call(input: str) -> str:
    # ruleid: AIK_python_B610
    return django.db.models.query.QuerySet.extra("dangerous " + input)

def do_call(input: str) -> str:
    # ok: AIK_python_B610
    return QuerySet.extra(select={"input"})

def do_call(input: str) -> str:
    # ok: AIK_python_B610
    return QuerySet.extra(select=["input"])

def do_call(input: str) -> str:
    # ruleid: AIK_python_B610
    return QuerySet.extra(select=[f"input {input}"])

def do_call(input: str) -> str:
    # ok: AIK_python_B610
    return QuerySet.extra(input) #noopengrep

def do_call(input: str) -> str:
    # ok: AIK_python_B610
    return QuerySet.extra( #noopengrep
        input
    )

def in_workflows(
        self, account: _account.Account | None = None
) -> "_dj_models.QuerySet[User]":
    import xuz.cost_processing.models.process_config as _process_config

    user_id_expression = (
        "blabelzrbalibrliba"
    )


    USER_IDS_IN_WORKFLOWS = "UNION".join(
        f"""
            (
            WITH unarchived_configs AS (
                SELECT * FROM {model._meta.db_table}
                WHERE is_archived=false
                {test}
            )
            SELECT DISTINCT {user_id_expression} as id
            )
        """
        for model in [
            _process_config.InvoiceProcessConfig,
            _process_config.AmendmentProcessConfig,
        ]
    )

    # ruleid: AIK_python_B610
    return self.get_queryset().extra(where=[f"id IN ({USER_IDS_IN_WORKFLOWS})"])