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

    return app
