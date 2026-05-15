"""
SQL → English translator.
Uses sqlparse to break the query into clauses, then produces a readable sentence.
For a production version, swap run() body with an LLM call.
"""

import sqlparse
from sqlparse.sql import IdentifierList, Identifier, Where
from sqlparse.tokens import Keyword, DML
import os
import google.generativeai as genai


def _extract_tables(parsed):
    from_seen = False
    tables = []
    for token in parsed.tokens:
        if token.ttype is DML and token.value.upper() == "SELECT":
            continue
        if token.ttype is Keyword and token.value.upper() == "FROM":
            from_seen = True
            continue
        if from_seen:
            if isinstance(token, IdentifierList):
                for ident in token.get_identifiers():
                    tables.append(ident.get_real_name())
                break
            elif isinstance(token, Identifier):
                tables.append(token.get_real_name())
                break
            elif token.ttype is Keyword:
                break
    return tables


def run(data: dict) -> str:
    sql = data.get("sql", "").strip()
    if not sql:
        raise ValueError("No SQL provided")

    parsed = sqlparse.parse(sql)[0]
    stmt_type = parsed.get_type() or "QUERY"

    parts = []

    # SELECT columns
    if stmt_type == "SELECT":
        columns = []
        select_seen = False
        for token in parsed.tokens:
            if token.ttype is DML and token.value.upper() == "SELECT":
                select_seen = True
                continue
            if select_seen:
                if isinstance(token, IdentifierList):
                    columns = [
                        i.get_alias() or i.get_real_name() or str(i)
                        for i in token.get_identifiers()
                    ]
                    break
                elif isinstance(token, Identifier):
                    columns = [token.get_alias() or token.get_real_name() or str(token)]
                    break
                elif token.ttype is Keyword:
                    break

        col_str = ", ".join(columns) if columns else "all columns"
        tables = _extract_tables(parsed)
        table_str = " and ".join(tables) if tables else "an unknown table"
        parts.append(f"Retrieve {col_str} from the {table_str} table.")

        # WHERE
        where = parsed.tokens
        for token in parsed.flatten():
            pass
        for token in parsed.tokens:
            if isinstance(token, Where):
                condition = str(token).replace("WHERE", "").strip()
                parts.append(f"Only include rows where {condition}.")
                break

        # ORDER BY / LIMIT
        flat = sql.upper()
        if "ORDER BY" in flat:
            idx = flat.index("ORDER BY")
            rest = sql[idx + 8 :].strip().split()[0]
            parts.append(f"Sort the results by {rest}.")
        if "LIMIT" in flat:
            idx = flat.index("LIMIT")
            limit_val = sql[idx + 5 :].strip().split()[0]
            parts.append(f"Return at most {limit_val} rows.")

    elif stmt_type == "INSERT":
        parts.append("Insert a new record into the database.")
    elif stmt_type == "UPDATE":
        parts.append("Update existing records in the database.")
    elif stmt_type == "DELETE":
        parts.append("Delete records from the database.")
    else:
        parts.append(f"Execute a {stmt_type} statement.")

    return " ".join(parts) if parts else "Could not parse this query."
