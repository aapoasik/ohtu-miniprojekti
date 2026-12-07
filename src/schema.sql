CREATE TABLE Books (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  key TEXT NOT NULL,
  title TEXT NOT NULL,
  year TEXT NOT NULL,
  author TEXT NOT NULL,
  publisher TEXT NOT NULL,
  address TEXT
  );

CREATE TABLE Articles (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  key TEXT NOT NULL,
  title TEXT NOT NULL,
  year TEXT NOT NULL,
  author TEXT NOT NULL,
  journal TEXT NOT NULL,
  pages TEXT,
  volume TEXT,
  month TEXT,
  doi TEXT
  );

CREATE TABLE Miscs (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  key TEXT,
  title TEXT,
  month TEXT,
  year TEXT,
  author TEXT,
  howpublished TEXT,
  note TEXT
  );

  CREATE TABLE Tags (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL UNIQUE
);

CREATE TABLE BookTags (
  book_id INTEGER NOT NULL,
  tag_id INTEGER NOT NULL,
  PRIMARY KEY (book_id, tag_id),
  FOREIGN KEY (book_id) REFERENCES Books(id) ON DELETE CASCADE,
  FOREIGN KEY (tag_id) REFERENCES Tags(id) ON DELETE CASCADE
);

CREATE TABLE ArticleTags (
  article_id INTEGER NOT NULL,
  tag_id INTEGER NOT NULL,
  PRIMARY KEY (article_id, tag_id),
  FOREIGN KEY (article_id) REFERENCES Articles(id) ON DELETE CASCADE,
  FOREIGN KEY (tag_id) REFERENCES Tags(id) ON DELETE CASCADE
);

CREATE TABLE MiscTags (
  misc_id INTEGER NOT NULL,
  tag_id INTEGER NOT NULL,
  PRIMARY KEY (misc_id, tag_id),
  FOREIGN KEY (misc_id) REFERENCES Miscs(id) ON DELETE CASCADE,
  FOREIGN KEY (tag_id) REFERENCES Tags(id) ON DELETE CASCADE
);