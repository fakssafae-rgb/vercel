"""
QATRA – Application Entry Point
Works with Vercel (serverless) and gunicorn (traditional server).
"""
import os
import sys

# Ensure this file's directory is always on the path
this_dir = os.path.dirname(os.path.abspath(__file__))
if this_dir not in sys.path:
    sys.path.insert(0, this_dir)

from app import create_app

env = os.environ.get("FLASK_ENV", "production")
app = create_app(env)

# Vercel looks for 'app' at module level — this line is required
application = app

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 8000)),
        debug=(env == "development"),
    )
