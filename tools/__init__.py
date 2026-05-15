# ──────────────────────────────────────────────────────────────────────────────
# TOOL REGISTRY
# To add a new tool:
#   1. Add an entry here
#   2. Create tools/<tool_id>.py with a run(data) function
#   That's it.
# ──────────────────────────────────────────────────────────────────────────────

TOOLS = {
    "sql-formatter": {
        "name": "SQL Formatter",
        "description": "Beautify and format SQL queries",
        "icon": "🗄️",
        "category": "SQL",
        "inputs": [
            {
                "id": "sql",
                "label": "SQL Query",
                "type": "textarea",
                "placeholder": "Paste your SQL here...",
            }
        ],
        "output_label": "Formatted SQL",
        "output_type": "code",  # "code" | "text"
    },
    "sql-to-english": {
        "name": "SQL → English",
        "description": "Translate SQL queries into plain English",
        "icon": "💬",
        "category": "SQL",
        "inputs": [
            {
                "id": "sql",
                "label": "SQL Query",
                "type": "textarea",
                "placeholder": "SELECT * FROM users WHERE ...",
            }
        ],
        "output_label": "Plain English",
        "output_type": "text",
    },
    "json-formatter": {
        "name": "JSON Formatter",
        "description": "Prettify and validate JSON",
        "icon": "{ }",
        "category": "JSON",
        "inputs": [
            {
                "id": "json",
                "label": "JSON Input",
                "type": "textarea",
                "placeholder": '{"key": "value", ...}',
            }
        ],
        "output_label": "Formatted JSON",
        "output_type": "code",
    },
}


# Group tools by category for the nav pane
def get_categories():
    cats = {}
    for tool_id, tool in TOOLS.items():
        cat = tool.get("category", "General")
        cats.setdefault(cat, []).append((tool_id, tool))
    return cats
