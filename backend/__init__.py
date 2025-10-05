from flask import Flask
from flask_cors import CORS
from backend.home import home
from backend.api import api


def create_app():
    app = Flask(__name__)
    CORS(app)
    app.register_blueprint(home)
    app.register_blueprint(api, url_prefix='/api')
    
    return app