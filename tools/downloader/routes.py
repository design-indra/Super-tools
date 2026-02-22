
from flask import Blueprint, render_template, request

downloader_bp = Blueprint("downloader", __name__, template_folder="templates")

@downloader_bp.route("/", methods=["GET","POST"])
def index():
    return render_template("index.html")
