class Publisher:
    def __init__(self, publisher_id, publisher_name):
        self.publisher_id = publisher_id
        self.publisher_name = publisher_name

    def display(self):
        print("Publisher ID:", self.publisher_id)
        print("Publisher name:", self.publisher_name)


class Book(Publisher):
    def __init__(self, publisher_id, publisher_name, title, author):
        super().__init__(publisher_id, publisher_name)
        self.title = title
        self.author = author

    def display(self):
        super().display()
        print("Title:", self.title)
        print("Author:", self.author)


class Python(Book):
    def __init__(self, publisher_id, publisher_name, title, author, price, pages):
        super().__init__(publisher_id, publisher_name, title, author)
        self.price = price
        self.pages = pages

    # Overriding the display method
    def display(self):
        super().display()
        print("Price:", self.price)
        print("Number of pages:", self.pages)


book = Python(101, "ABC Publications", "Python Programming",
              "John Smith", 450, 320)
book.display()
