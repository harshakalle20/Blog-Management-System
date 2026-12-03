from math import ceil

from flask import render_template, redirect, url_for, flash, abort, request
from flask_login import login_required, current_user
from sqlalchemy import or_
from app.extensions import db
from app.models import Article
from app.forms import ArticleForm
from app.articles import articles_bp  # import blueprint from package


@articles_bp.route("/")
def list_articles():
    search = request.args.get("q", "").strip()[:100]
    sort = request.args.get("sort", "newest")
    if sort not in {"newest", "oldest"}:
        sort = "newest"

    query = Article.query
    if search:
        escaped_search = (
            search.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
        )
        search_pattern = f"%{escaped_search}%"
        query = query.filter(
            or_(
                Article.title.ilike(search_pattern, escape="\\"),
                Article.content.ilike(search_pattern, escape="\\"),
            )
        )

    total_articles = query.count()
    per_page = 6
    total_pages = max(1, ceil(total_articles / per_page))
    page = max(1, request.args.get("page", 1, type=int) or 1)
    page = min(page, total_pages)
    ordering = Article.created_at.asc() if sort == "oldest" else Article.created_at.desc()
    tie_breaker = Article.id.asc() if sort == "oldest" else Article.id.desc()
    articles = (
        query.order_by(ordering, tie_breaker)
        .offset((page - 1) * per_page)
        .limit(per_page)
        .all()
    )

    return render_template(
        "articles/list.html",
        articles=articles,
        search=search,
        sort=sort,
        page=page,
        total_pages=total_pages,
        total_articles=total_articles,
        pagination_start=max(1, page - 2),
        pagination_end=min(total_pages, page + 2),
    )


@articles_bp.route("/new", methods=["GET", "POST"])
@login_required
def create():
    form = ArticleForm()
    if form.validate_on_submit():
        article = Article(
            title=form.title.data,
            content=form.content.data,
            author_id=current_user.id,
        )
        db.session.add(article)
        db.session.commit()
        flash("Article published successfully!", "success")
        return redirect(url_for("articles.detail", id=article.id))
    return render_template("articles/create.html", form=form)


@articles_bp.route("/<int:id>")
def detail(id):
    article = Article.query.get_or_404(id)
    return render_template("articles/detail.html", article=article)


@articles_bp.route("/<int:id>/edit", methods=["GET", "POST"])
@login_required
def edit(id):
    article = Article.query.get_or_404(id)
    if article.author_id != current_user.id:
        abort(403)

    form = ArticleForm(obj=article)
    if form.validate_on_submit():
        article.title = form.title.data
        article.content = form.content.data
        db.session.commit()
        flash("Article updated successfully!", "success")
        return redirect(url_for("articles.detail", id=article.id))

    return render_template("articles/edit.html", form=form, article=article)


@articles_bp.route("/<int:id>/delete", methods=["POST"])
@login_required
def delete(id):
    article = Article.query.get_or_404(id)
    if article.author_id != current_user.id:
        abort(403)

    db.session.delete(article)
    db.session.commit()
    flash("Article deleted.", "info")
    return redirect(url_for("main.dashboard"))