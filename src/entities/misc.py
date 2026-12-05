class Misc:
    def __init__(self, misc_id, key, title, author, month, year, howpublished, note):
        self.id = misc_id
        self.key = key
        self.title = title
        self.author = author
        self.year = year
        self.month = month
        self.howpublished = howpublished
        self.note = note

    def __str__(self):
        reference = f"{self.title}, {self.howpublished}, {self.month}, {self.year}. {self.note}"
        if self.author:
            reference = f"{self.author}. " + reference
        elif self.key:
            reference = f"{self.key}. " + reference
        return reference
