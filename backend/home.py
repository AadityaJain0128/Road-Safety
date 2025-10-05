from flask import jsonify, Blueprint

home = Blueprint("home", __name__)

@home.route("/", methods=['GET'])
def home():
    return "Running"