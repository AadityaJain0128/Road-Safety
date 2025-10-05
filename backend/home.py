from flask import jsonify, Blueprint

home = Blueprint("home", __name__)

@home.route("/", methods=['GET'])
def homepage():
    return jsonify("Up", "and", "Running")