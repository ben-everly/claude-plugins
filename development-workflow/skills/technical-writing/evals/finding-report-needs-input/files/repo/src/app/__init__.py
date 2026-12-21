from flask import Flask

from app import admin, metrics


def create_app():
    app = Flask(__name__)
    app.register_blueprint(admin.bp)
    app.register_blueprint(metrics.bp)
    return app
