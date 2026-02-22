
from flask import Blueprint, render_template, request

qrsave_bp = Blueprint("qrsave", __name__, template_folder="templates")

@qrsave_bp.route("/", methods=["GET","POST"])
def index():
    return render_template("index.html")
