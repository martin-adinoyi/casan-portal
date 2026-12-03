"""app.py: starts the CASAN portal."""

from flask import Flask
import config

app = Flask(__name__)


@app.route("/")
def home():
    okene = config.DEANERIES["okene"]
    return f"CASAN Portal - {okene['name']} - {len(config.PARISHES)} parishes loaded"


if __name__ == "__main__":
    app.run(debug=True)
