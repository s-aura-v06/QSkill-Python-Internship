"""Flask application factory."""
from flask import Flask, jsonify
from config import Config


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_object(Config)
    if test_config:
        app.config.update(test_config)

    from app.routes import main
    app.register_blueprint(main)

    @app.after_request
    def add_security_headers(response):
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "DENY")
        response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        response.headers.setdefault("Permissions-Policy", "camera=(), microphone=(), geolocation=()")
        response.headers.setdefault("Content-Security-Policy", "default-src 'self' https: data:; script-src 'self' https://cdn.jsdelivr.net 'unsafe-inline'; style-src 'self' https: 'unsafe-inline'; img-src 'self' https: data: blob:; connect-src 'self' https:")
        return response

    @app.errorhandler(413)
    def request_too_large(_error):
        return jsonify({"error": "Upload is too large. Maximum total attachment size is 250 MB.", "error_type": "upload_too_large"}), 413

    return app
