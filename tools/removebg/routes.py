
from flask import Blueprint, render_template, request

removebg_bp = Blueprint("removebg", __name__, template_folder="templates")

@removebg_bp.route("/", methods=["GET","POST"])
def index():
    return render_template("index.html")
