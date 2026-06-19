from flask import Flask
from app.__init__ import create_app
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))
app = Flask(__name__)
app = create_app()

if __name__ == '__main__':
    app.run(debug=True)
