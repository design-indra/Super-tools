
from flask import Blueprint, render_template, request

linkshort_bp = Blueprint("linkshort", __name__, template_folder="templates")

@linkshort_bp.route("/", methods=["GET","POST"])
def index():
    return render_template("index.html")
