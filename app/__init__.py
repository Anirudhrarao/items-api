import itertools

from flask import Flask, jsonify, request


def create_app():
    app = Flask(__name__)
    items = {}
    id_counter = itertools.count(1)

    @app.get("/health")
    def health():
        return jsonify(status="ok")

    @app.post("/items")
    def create_item():
        data = request.get_json(silent=True) or {}
        name = data.get("name")
        if not name or not isinstance(name, str):
            return jsonify(error="name is required"), 400

        item_id = next(id_counter)
        item = {"id": item_id, "name": name.strip(), "price": data.get("price", 0)}
        items[item_id] = item
        return jsonify(item), 201

    @app.get("/items")
    def list_items():
        return jsonify(list(items.values()))

    @app.get("/items/<int:item_id>")
    def get_item(item_id):
        item = items.get(item_id)
        if item is None:
            return jsonify(error="item not found"), 404
        return jsonify(item)

    @app.put("/items/<int:item_id>")
    def update_item(item_id):
        item = items.get(item_id)
        if item is None:
            return jsonify(error="item not found"), 404

        data = request.get_json(silent=True) or {}
        name = data.get("name", item["name"])
        if not name or not isinstance(name, str):
            return jsonify(error="name must be non-empty text"), 400

        item["name"] = name.strip()
        item["price"] = data.get("price", item["price"])
        return jsonify(item)

    @app.delete("/items/<int:item_id>")
    def delete_item(item_id):
        if item_id not in items:
            return jsonify(error="item not found"), 404
        del items[item_id]
        return "", 204

    return app
