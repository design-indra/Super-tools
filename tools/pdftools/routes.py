
from flask import Blueprint, render_template, request

pdftools_bp = Blueprint("pdftools", __name__, template_folder="templates")

@pdftools_bp.route("/", methods=["GET","POST"])
def index():
    return render_template("index.html")
