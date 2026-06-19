from flask import Flask
from precision_metric.normalization import download_nltk_data

def create_app():
    app = Flask(__name__)
    from app.endpoints import main
    app.register_blueprint(main)
    # Ensure NLTK data packages are available
    download_nltk_data()
    return app
