
from flask import Flask, render_template
import os

app = Flask(__name__)

# Register blueprints
from tools.qrsave.routes import qrsave_bp
from tools.compressimg.routes import compressimg_bp
from tools.texttospeech.routes import texttospeech_bp
from tools.pdftools.routes import pdftools_bp
from tools.linkshort.routes import linkshort_bp
from tools.removebg.routes import removebg_bp
from tools.downloader.routes import downloader_bp

app.register_blueprint(qrsave_bp, url_prefix="/qrsave")
app.register_blueprint(compressimg_bp, url_prefix="/compressimg")
app.register_blueprint(texttospeech_bp, url_prefix="/texttospeech")
app.register_blueprint(pdftools_bp, url_prefix="/pdftools")
app.register_blueprint(linkshort_bp, url_prefix="/linkshort")
app.register_blueprint(removebg_bp, url_prefix="/removebg")
app.register_blueprint(downloader_bp, url_prefix="/downloader")

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
