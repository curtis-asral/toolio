import sqlparse


def run(data: dict) -> str:
    sql = data.get("sql", "").strip()
    if not sql:
        raise ValueError("No SQL provided")
    return sqlparse.format(
        sql,
        reindent=True,
        keyword_case="upper",
        identifier_case="lower",
        strip_comments=False,
        indent_width=4,
    )
