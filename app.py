"""
Inman Family Heritage Website
A Flask application showcasing the Inman family coat of arms and genealogy tree.
"""
import os
from flask import Flask, render_template

# Initialize Flask app
app = Flask(__name__)

# Configuration
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

@app.route("/")
def home():
    """Render the home page with the Inman coat of arms."""
    return render_template("index.html")

@app.route("/tree")
def tree():
    """Render the family tree page with interactive Mermaid diagram."""
    return render_template("tree.html")

@app.errorhandler(404)
def page_not_found(e):
    """Handle 404 errors with a custom page."""
    return render_template("index.html"), 404

@app.errorhandler(500)
def internal_server_error(e):
    """Handle 500 errors gracefully."""
    return render_template("index.html"), 500

if __name__ == "__main__":
    # Get port from environment variable (for Render) or use 5050 for local dev
    port = int(os.environ.get("PORT", 5050))
    # Get debug mode from environment (False in production)
    debug = os.environ.get("FLASK_ENV") == "development"

    app.run(host="0.0.0.0", port=port, debug=debug)
