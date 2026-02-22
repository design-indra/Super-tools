
from flask import Blueprint, render_template, request

compressimg_bp = Blueprint("compressimg", __name__, template_folder="templates")

@compressimg_bp.route("/", methods=["GET","POST"])
def index():
    return render_template("index.html")
