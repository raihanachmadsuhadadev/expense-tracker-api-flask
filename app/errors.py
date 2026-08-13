from flask import jsonify
from werkzeug.exceptions import HTTPException

def validation_error(details): return jsonify(error={"message": "Validation failed.", "details": details}), 422

def register_error_handlers(app):
    @app.errorhandler(400)
    def bad_request(error): return jsonify(error={"message": "Bad request."}), 400
    @app.errorhandler(404)
    def not_found(error): return jsonify(error={"message": "Resource not found."}), 404
    @app.errorhandler(405)
    def method_not_allowed(error): return jsonify(error={"message": "Method not allowed."}), 405
    @app.errorhandler(422)
    def unprocessable(error): return jsonify(error={"message": "Unprocessable entity."}), 422
    @app.errorhandler(500)
    def server_error(error): return jsonify(error={"message": "Internal server error."}), 500
