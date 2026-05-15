# devtools

A minimal, extensible developer tools website built with Flask.

## Setup

```bash
python -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open http://localhost:5000

---

## Adding a New Tool (2-step process)

### Step 1 — Register the tool in `tools/__init__.py`

Add an entry to the `TOOLS` dict:

```python
"my-new-tool": {
    "name": "My New Tool",
    "description": "What it does in one sentence",
    "icon": "🔧",
    "category": "General",        # Groups tools in the sidebar
    "inputs": [
        {
            "id": "input1",
            "label": "Label shown above the field",
            "type": "textarea",   # textarea | text | select
            "placeholder": "hint text...",
        },
        # Add more inputs as needed
        # For select type, also add: "options": [{"value": "a", "label": "Option A"}]
    ],
    "output_label": "Result",
    "output_type": "code",        # "code" (monospace) | "text" (prose)
},
```

### Step 2 — Create `tools/my-new-tool.py`

```python
def run(data: dict) -> str:
    value = data.get("input1", "").strip()
    if not value:
        raise ValueError("No input provided")

    # Your logic here
    result = value.upper()   # example

    return result
```

That's it. The tool is live at `/my-new-tool`.

---

## Project Structure

```
devtools/
├── app.py                  # Flask routes (rarely need to touch)
├── requirements.txt
├── tools/
│   ├── __init__.py         # ← TOOL REGISTRY (edit this to add tools)
│   ├── sql-formatter.py
│   ├── sql-to-english.py
│   └── json-formatter.py
├── templates/
│   └── tool.html           # Single Jinja2 template for all tools
└── static/
    ├── css/style.css        # All styling + light/dark theme
    └── js/app.js            # Run button, copy, theme toggle, sidebar
```

## Input Types Reference

| type       | Renders as             | Extra keys              |
|------------|------------------------|-------------------------|
| `textarea` | Multi-line code editor | `placeholder`           |
| `text`     | Single-line input      | `placeholder`           |
| `select`   | Dropdown               | `options: [{value, label}]` |

## Keyboard Shortcut
`Ctrl+Enter` / `Cmd+Enter` runs the active tool from anywhere on the page.
