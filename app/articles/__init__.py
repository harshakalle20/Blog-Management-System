from flask import Blueprint

articles_bp = Blueprint("articles", __name__, url_prefix="/article")

from app.articles import routes  # noqa: E402,F401