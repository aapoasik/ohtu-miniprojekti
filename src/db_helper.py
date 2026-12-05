import os
from sqlalchemy import text
from config import db, app

def reset_db():
    print("Clearing contents from tables")
    db.session.execute(text("DELETE FROM Books"))
    db.session.execute(text("DELETE FROM Articles"))
    db.session.execute(text("DELETE FROM Miscs"))
    db.session.execute(text("DELETE FROM Tags"))
    db.session.execute(text("DELETE FROM BookTags"))
    db.session.execute(text("DELETE FROM ArticleTags"))
    db.session.execute(text("DELETE FROM MiscTags"))
    db.session.commit()

def tables():
    """Returns all table names from the database"""
    sql = text(
        "SELECT name FROM sqlite_master "
        "WHERE type = 'table' AND name NOT LIKE 'sqlite_%'"
    )

    result = db.session.execute(sql)
    return [row[0] for row in result.fetchall()]

def setup_db():
    """
        Creating the database
        If database tables already exist, those are dropped before the creation
    """
    tables_in_db = tables()
    if len(tables_in_db) > 0:
        print(f"Tables exist, dropping: {', '.join(tables_in_db)}")
        for table in tables_in_db:
            sql = text(f"DROP TABLE {table}")
            db.session.execute(sql)
        db.session.commit()

    print("Creating database")

    # Read schema from schema.sql file
    schema_path = os.path.join(os.path.dirname(__file__), 'schema.sql')
    with open(schema_path, 'r') as f:
        schema_sql = f.read().strip()
    for statement in schema_sql.split(";"):
        if statement.strip():
            db.session.execute(text(statement))

    db.session.commit()
if __name__ == "__main__":
    with app.app_context():
        setup_db()
