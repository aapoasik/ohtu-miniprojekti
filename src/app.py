from flask import redirect, render_template, request, jsonify, flash, Flask, Response, url_for
from db_helper import reset_db
from repositories.todo_repository import (get_books, get_articles, get_miscs, create_book,
                                        create_article, create_misc, get_book, update_book,
                                        get_article, update_article, get_misc, update_misc,
                                        remove_book, remove_article, remove_misc,
                                        find_citation, get_tags, create_tag, delete_tag,
                                        get_book_tags, get_article_tags, get_misc_tags,
                                        set_book_tags, set_article_tags, set_misc_tags)
from config import app, test_env

import calendar
from flask import (
    redirect, render_template, request, jsonify,
    flash, Flask, Response, url_for)

from db_helper import reset_db
from repositories.todo_repository import (
    get_books, get_articles, create_book,
    create_article, get_book, update_book, get_article,
    update_article, remove_book, remove_article, find_citation,
    get_tags, create_tag, delete_tag, get_book_tags, get_article_tags,
    set_book_tags, set_article_tags)

from config import app, test_env
from doi_service import lookup_doi, DOILookupError

def get_surname(author):
    if not author or not author.strip():
        return ""

    name_parts = author.strip().split()
    return name_parts[-1].casefold()

def get_year_sort_key(year):
    try:
        return int(year)
    except (TypeError, ValueError):
        return None

@app.route("/")
def index():
    books = get_books()
    articles = get_articles()
    miscs = get_miscs()
    tags = get_tags()

    books_order = request.args.get("books_order", "asc")
    articles_order = request.args.get("articles_order", "asc")
    miscs_order = request.args.get("miscs_order", "asc")
    books_sort = request.args.get("books_sort", "title")
    articles_sort = request.args.get("articles_sort", "title")
    miscs_sort = request.args.get("miscs_sort", "title")

    selected_book_id = request.args.get("book", type=int)
    selected_article_id = request.args.get("article", type=int)
    selected_misc_id = request.args.get("misc", type=int)

    selected_book = next(
        (book for book in books if book.id == selected_book_id),
        None)

    selected_article = next(
        (article for article in articles if article.id == selected_article_id),
        None)

    selected_misc = next(
        (misc for misc in miscs if misc.id == selected_misc_id),
        None)

    if books_sort == "year":
        books = sorted(
            books,
            key=lambda book: (
                get_year_sort_key(book.year) is None,
                (get_year_sort_key(book.year) or 0)
                * (-1 if books_order == "desc" else 1)
            )
        )
    else:
        books = sorted(
            books,
            key=lambda book: (
                get_surname(book.author)
                if books_sort == "author"
                else book.title.casefold()
            ),
            reverse=(books_order == "desc"))

    if articles_sort == "year":
        articles = sorted(
            articles,
            key=lambda article: (
                get_year_sort_key(article.year) is None,
                (get_year_sort_key(article.year) or 0)
                * (-1 if articles_order == "desc" else 1)
            )
        )
    else:
        articles = sorted(
            articles,
            key=lambda article: (
                get_surname(article.author)
                if articles_sort == "author"
                else article.title.casefold()
            ),
            reverse=(articles_order == "desc"))

    books = sorted(
        books,
        key=lambda book: (
            get_surname(book.author)
            if books_sort == "author"
            else book.title.casefold()
        ),
        reverse=books_order == "desc")

    articles = sorted(
        articles,
        key=lambda article: (
            get_surname(article.author)
            if articles_sort == "author"
            else article.title.casefold()
        ),
        reverse=articles_order == "desc")

    miscs = sorted(
        miscs,
        key=lambda misc: (
            get_surname(misc.author)
            if miscs_sort == "author"
            else misc.title.casefold()
        ),
        reverse=miscs_order == "desc")

    books_tags = {
        book.id: get_book_tags(book.id)
        for book in books}

    articles_tags = {
        article.id: get_article_tags(article.id)
        for article in articles}

    miscs_tags = {
        misc.id: get_misc_tags(misc.id)
        for misc in miscs}


    return render_template(
        "index.html",
        books=books,
        articles=articles,
        miscs=miscs,
        tags=tags,
        books_order=books_order,
        articles_order=articles_order,
        miscs_order=miscs_order,
        books_sort=books_sort,
        articles_sort=articles_sort,
        miscs_sort=miscs_sort,
        selected_book=selected_book,
        selected_book_id=selected_book_id,
        selected_article=selected_article,
        selected_article_id=selected_article_id,
        selected_misc=selected_misc,
        selected_misc_id=selected_misc_id,
        books_tags=books_tags,
        articles_tags=articles_tags,
        miscs_tags=miscs_tags
        )

@app.route("/new_book")
def new():
    return render_template("new_book.html")

@app.route("/new_article")
def new_article():
    return render_template("new_article.html")
@app.route("/lookup_doi", methods=["POST"])
def doi_lookup():
    data = request.get_json(silent=True) or {}
    doi = data.get("doi", "")

    try:
        if not isinstance(doi, str) or not doi.strip():
            raise DOILookupError("Please enter a DOI")

        article_data = lookup_doi(doi)
        return jsonify(article_data)

    except DOILookupError as error:
        return jsonify({"error": str(error)}), 400
      
@app.route("/new_misc")
def new_misc():
    return render_template("new_misc.html")

@app.route("/create_book", methods=["POST"])
def books_creation():
    key = request.form.get("key")
    author = request.form.get("author")
    title = request.form.get("title")
    year = request.form.get("year")
    publisher = request.form.get("publisher")
    address = request.form.get("address")

    try:
        if not all([key, author, title, year, publisher]):
            raise ValueError("Please fill in all required fields")
        if len(year.strip()) != 4 or not year.strip().isdigit():
            raise ValueError("Enter only 4 digits")
        create_book(key, title, author, year, publisher, address)

        return redirect("/")

    except Exception as error:
        flash(str(error))
        return redirect("/new_book")

@app.route("/create_article", methods=["POST"])
def article_creation():
    key = request.form.get("key")
    author = request.form.get("author")
    title = request.form.get("title")
    year = request.form.get("year")
    journal = request.form.get("journal")
    pages = request.form.get("pages")
    volume = request.form.get("volume")
    month = request.form.get("month")
    doi = request.form.get("doi")

    months = list(calendar.month_name[1:])
    months_abbreviated = ["Sept." if month_name == "September"
                        else f"{month_name[:3]}." if len(month_name) > 4
                        else month_name for month_name in months]

    try:
        if not all([key, author, title, year, journal]):
            raise ValueError("Please fill in all required fields")

        if not all([key.strip(), author.strip(), title.strip(), year.strip(), journal.strip()]):
            raise ValueError("Must not contain only spaces")

        if len(year) != 4 or not year.isdigit():
            raise ValueError("Enter only 4 digits")

        if volume and not volume.isdigit():
            raise ValueError("Invalid volume")

        if month and (not month.strip() or
                      (month not in months and month not in months_abbreviated)):
            raise ValueError("Invalid month")
        
        if month and (not month.strip() or
        (month not in months and month not in months_abbreviated)):

            raise ValueError("Invalid month")

        if pages and (not pages.strip() or not any(page.isdigit() for page in pages)):
            raise ValueError("Invalid pages")

        if doi and (not doi.strip() or not "10." in doi or not "/" in doi):
            raise ValueError("invalid doi")

    # Tallennetaan artikkeli tietokantaan
        create_article(key, title, author, year, journal, pages, volume, month, doi)
        return redirect("/")

    except Exception as error:
        flash(str(error))
        return redirect("/new_article")
    return None

@app.route("/create_misc", methods=["POST"])
def misc_creation():
    key = request.form.get("key")
    author = request.form.get("author")
    title = request.form.get("title")
    month = request.form.get("month")
    year = request.form.get("year")
    howpublished = request.form.get("howpublished")
    note = request.form.get("note")

    months = list(calendar.month_name[1:])
    months_abbreviated = ["Sept." if month_name == "September"
                        else f"{month_name[:3]}." if len(month_name) > 4
                        else month_name for month_name in months]

    try:
        if not author and not key:
            raise ValueError("Enter a key or author")

        if month and (not month.strip() or
        (month not in months and month not in months_abbreviated)):
            raise ValueError("Invalid month")

        create_misc(key, title, author, month, year, howpublished, note)
        return redirect("/")

    except Exception as error:
        flash(str(error))
        return redirect("/new_misc")
    return None

@app.route("/edit_book/<int:book_id>", methods=["GET", "POST"])
def edit_book(book_id):
    book = get_book(book_id)

    if request.method == "GET":
        next_page = request.args.get("next_page") or request.referrer or "/"
        return render_template("edit_book.html", book=book, next_page=next_page)
    if request.method == "POST":
        key = request.form.get("key")
        author = request.form.get("author")
        title = request.form.get("title")
        year = request.form.get("year")
        publisher = request.form.get("publisher")
        address = request.form.get("address")
        next_page = request.form["next_page"]

        try:
            if not all([key, author, title, year, publisher]):
                raise ValueError("Please fill in all required fields")
            if len(year.strip()) != 4 or not year.strip().isdigit():
                raise ValueError("Enter only 4 digits")
            update_book(book_id, key, title, author, year, publisher, address)

            return redirect(next_page)

        except Exception as error:
            flash(str(error))

            return redirect(
                url_for("edit_book", book_id=book_id, next_page=next_page)
            )
    return None

@app.route("/edit_article/<int:article_id>", methods=["GET", "POST"])
def edit_article(article_id):
    article = get_article(article_id)

    if request.method == "GET":
        next_page = request.args.get("next_page") or request.referrer or "/"
        return render_template(
            "edit_article.html",
            article=article,
            next_page=next_page
        )

    key = request.form.get("key")
    author = request.form.get("author")
    title = request.form.get("title")
    year = request.form.get("year")
    journal = request.form.get("journal")
    pages = request.form.get("pages")
    volume = request.form.get("volume")
    month = request.form.get("month")
    doi = request.form.get("doi")
    next_page = request.form.get("next_page") or "/"

    months = list(calendar.month_name[1:])
    months_abbreviated = [
        "Sept." if month_name == "September"
        else f"{month_name[:3]}." if len(month_name) > 4
        else month_name
        for month_name in months
    ]

    try:
        if not all([key, author, title, year, journal]):
            raise ValueError("Please fill in all required fields")

        if not all([
            key.strip(), author.strip(), title.strip(),
            year.strip(), journal.strip()
        ]):
            raise ValueError("Must not contain only spaces")

        if len(year.strip()) != 4 or not year.strip().isdigit():
            raise ValueError("Enter only 4 digits")

        if volume and not volume.isdigit():
            raise ValueError("Invalid volume")

        if month and month not in months and month not in months_abbreviated:
            raise ValueError("Invalid month")

        if pages and (not pages.strip() or not any(page.isdigit() for page in pages)):
            raise ValueError("Invalid pages")

        if doi and (not doi.strip() or "10." not in doi or "/" not in doi):
            raise ValueError("invalid doi")

        update_article(
            article_id, key, title, author, year, journal,
            pages, volume, month, doi
        )

        return redirect(next_page)
      
    except Exception as error:
        flash(str(error))
        return redirect(
            url_for("edit_article", article_id=article_id, next_page=next_page)
        )

@app.route("/edit_misc/<int:misc_id>", methods=["GET", "POST"])
def edit_misc(misc_id):
    misc = get_misc(misc_id)

    if request.method == "GET":
        return render_template("edit_misc.html", misc=misc, next_page=request.referrer)
    if request.method == "POST":
        key = request.form.get("key")
        author = request.form.get("author")
        title = request.form.get("title")
        month = request.form.get("month")
        year = request.form.get("year")
        howpublished = request.form.get("howpublished")
        note = request.form.get("note")
        next_page = request.form["next_page"]

        months = list(calendar.month_name[1:])
        months_abbreviated = ["Sept." if month_name == "September"
                            else f"{month_name[:3]}." if len(month_name) > 4
                            else month_name for month_name in months]

        try:
            if not author and not key:
                raise ValueError("Enter a key or author")

            if month and (not month.strip() or (month not in months and
                                                month not in months_abbreviated)):
                raise ValueError("Invalid month")

            update_misc(misc_id, key, author, title, month, year,
                        howpublished, note)
            return redirect(next_page)

        except Exception as error:
            flash(str(error))
            return redirect(f"/edit_misc/{misc_id}", next_page=next_page)
    return None

@app.route("/remove_book/<int:book_id>", methods=["GET", "POST"])
def delete_book(book_id):
    book = get_book(book_id)

    if request.method == "GET":
        return render_template("remove_book.html", book=book, next_page=request.referrer)

    if request.method == "POST":
        next_page = request.form["next_page"]
        if "continue" in request.form:
            remove_book(book_id)
        return redirect(next_page)
    return None

@app.route("/remove_article/<int:article_id>", methods=["GET", "POST"])
def delete_article(article_id):
    article = get_article(article_id)

    if request.method == "GET":
        return render_template("remove_article.html", article=article, next_page=request.referrer)

    if request.method == "POST":
        next_page = request.form["next_page"]
        if "continue" in request.form:
            remove_article(article_id)
        return redirect(next_page)
    return None

@app.route("/remove_misc/<int:misc_id>", methods=["GET", "POST"])
def delete_misc(misc_id):
    misc = get_misc(misc_id)

    if request.method == "GET":
        return render_template("remove_misc.html", misc=misc, next_page=request.referrer)

    if request.method == "POST":
        next_page = request.form["next_page"]
        if "continue" in request.form:
            remove_misc(misc_id)
        return redirect(next_page)
    return None

@app.route("/download")
def download():
    books = get_books()
    articles = get_articles()
    miscs = get_miscs()

    file_content = """"""

    for book in books:
        file_content += f"""@book{{{book.key},
    author = {{{book.author}}},
    title = {{{book.title}}},
    publisher = {{{book.publisher}}},
    year = {{{book.year}}},
    address = {{{book.address}}}
}}

"""

    for article in articles:
        file_content += f"""@article{{{article.key},
    author = {{{article.author}}},
    title = {{{article.title}}},
    journal = {{{article.journal}}},
    year = {{{article.year}}},
    volume = {{{article.volume}}},
    pages = {{{article.pages}}},
    month = {{{article.month}}},
    doi = {{{article.doi}}}
}}

"""

    for misc in miscs:
        file_content += f"""@misc{{{misc.key},
    author = {{{misc.author}}},
    title = {{{misc.title}}},
    month = {{{misc.month}}},
    year = {{{misc.year}}},
    howpublished = {{{misc.howpublished}}},
    note = {{{misc.note}}}
}}

"""

    return Response(file_content,
                    mimetype="application/x-bibtex",
                    headers={"Content-Disposition": "attachment; filename=references.bib"}
                    )

@app.route("/search_citation")
def search_citation():
    query = request.args.get("query", "")
    selected_book_id = request.args.get("book", type=int)
    selected_article_id = request.args.get("article", type=int)
    selected_misc_id = request.args.get("misc", type=int)

    if query:
        results = find_citation(query)
    else:
        query = ""
        results = {"articles": [], "books": [], "miscs": []}

    selected_book = next(
    (book for book in results["books"] if book.id == selected_book_id), None)

    selected_article = next(
    (article for article in results["articles"] if article.id == selected_article_id), None)

    selected_misc = next(
    (misc for misc in results["miscs"] if misc.id == selected_misc_id), None)

    books_tags = {book.id: get_book_tags(book.id)
        for book in results["books"]}
    articles_tags = {article.id: get_article_tags(article.id)
        for article in results["articles"]}
    miscs_tags = {misc.id: get_misc_tags(misc.id)
        for misc in results["miscs"]}

    return render_template("search_citation.html", query=query, **results,
        selected_book=selected_book,
        selected_book_id=selected_book_id,
        books_tags=books_tags,
        selected_article=selected_article,
        selected_article_id=selected_article_id,
        articles_tags=articles_tags,
        selected_misc=selected_misc,
        selected_misc_id=selected_misc_id,
        miscs_tags=miscs_tags)

@app.route("/create_tag", methods=["POST"])
def tag_creation():
    name = request.form.get("name", "")

    try:
        if not name.strip():
            raise ValueError("Tag name cannot be empty")

        create_tag(name)
        return redirect(request.referrer or "/")

    except Exception as error:
        flash(str(error))
        return redirect(request.referrer or "/")

@app.route("/delete_tag/<int:tag_id>", methods=["POST"])
def tag_deletion(tag_id):
    delete_tag(tag_id)
    return redirect(request.referrer or "/")

@app.route("/set_book_tags/<int:book_id>", methods=["POST"])
def book_tags_update(book_id):
    tag_ids = request.form.getlist("tag_ids", type=int)
    set_book_tags(book_id, tag_ids)
    return redirect(request.referrer or "/")

@app.route("/set_article_tags/<int:article_id>", methods=["POST"])
def article_tags_update(article_id):
    tag_ids = request.form.getlist("tag_ids", type=int)
    set_article_tags(article_id, tag_ids)
    return redirect(request.referrer or "/")

@app.route("/set_misc_tags/<int:misc_id>", methods=["POST"])
def misc_tags_update(misc_id):
    tag_ids = request.form.getlist("tag_ids", type=int)
    set_misc_tags(misc_id, tag_ids)
    return redirect(request.referrer or "/")


# testausta varten oleva reitti
if test_env:
    @app.route("/reset_db")
    def reset_database():
        reset_db()
        return jsonify({ 'message': "db reset" })

if __name__ == "__main__":
    app.run(debug=True)
