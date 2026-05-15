import json


def run(data: dict) -> str:
    raw = data.get("json", "").strip()
    if not raw:
        raise ValueError("No JSON provided")
    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON: {e}")
    return json.dumps(parsed, indent=2, ensure_ascii=False)
