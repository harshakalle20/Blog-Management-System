from flask import render_template
from flask_login import login_required, current_user
from app.models import Article
from app.main import main_bp  # import blueprint from package


@main_bp.route("/")
def index():
    articles = (
        Article.query.order_by(Article.created_at.desc(), Article.id.desc())
        .limit(5)
        .all()
    )
    return render_template("main/index.html", articles=articles)


@main_bp.route("/dashboard")
@login_required
def dashboard():
    articles = (
        Article.query.filter_by(author_id=current_user.id)
        .order_by(Article.created_at.desc())
        .all()
    )
    return render_template("main/dashboard.html", articles=articles)