from flask import Flask, render_template, request, jsonify
from tools import TOOLS, get_categories
import importlib

app = Flask(__name__)


@app.context_processor
def inject_globals():
    return {"categories": get_categories()}


@app.route("/")
def index():
    # Redirect to first tool
    first = next(iter(TOOLS))
    return render_template("tool.html", tools=TOOLS, active=first, **TOOLS[first])


@app.route("/<tool_id>")
def tool_page(tool_id):
    if tool_id not in TOOLS:
        return render_template("404.html", tools=TOOLS), 404
    return render_template("tool.html", tools=TOOLS, active=tool_id, **TOOLS[tool_id])


@app.route("/api/<tool_id>", methods=["POST"])
def tool_api(tool_id):
    if tool_id not in TOOLS:
        return jsonify({"error": "Tool not found"}), 404
    try:
        import importlib.util, os

        path = os.path.join(os.path.dirname(__file__), "tools", f"{tool_id}.py")
        spec = importlib.util.spec_from_file_location(tool_id, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        data = request.get_json()
        result = module.run(data)
        return jsonify({"result": result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
