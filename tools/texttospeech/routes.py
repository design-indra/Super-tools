
from flask import Blueprint, render_template, request

texttospeech_bp = Blueprint("texttospeech", __name__, template_folder="templates")

@texttospeech_bp.route("/", methods=["GET","POST"])
def index():
    return render_template("index.html")
