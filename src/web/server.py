import sys
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from flask import Flask  # noqa: E402

from web.paths import STATIC_DIR  # noqa: E402
from web.routes import register_routes  # noqa: E402

app = Flask(__name__, static_folder=str(STATIC_DIR), static_url_path="")
register_routes(app)

if __name__ == "__main__":
    app.run(debug=True, port=5050, threaded=True)
