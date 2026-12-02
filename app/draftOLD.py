from app.database import SessionLocal
from app.models.book import Book
from app.models.chapter import Chapter
from app.models.paragraph import Paragraph

test_book = {
    "title": "The Lost Island",
    "author": "John Smith",
    "language": "en"
}

test_chapter_1 = {
    "title": "the arrival",
    'position': 1
}

test_chapter_2 ={
    "title": "the forest",
    'position': 2
}



def create_test_book():
    with SessionLocal() as session:
        book = Book(**test_book)
        session.add(book)
        session.commit()
        return book.id


def read_test_book(book_id):
    with SessionLocal() as session:
        book = session.get(Book, book_id)
        return book


def create_test_chapter(book_id, chapter_data):
    with SessionLocal() as session:
        chapter = Chapter(**chapter_data)
        chapter.book_id = book_id
        session.add(chapter)
        session.commit()
        return chapter.id

# book = read_test_book(book_id=first_book_id)

# create_test_chapter(2, test_chapter_1)
# create_test_chapter(2, test_chapter_2)



# создание главы через модель
def create_chapter_new(book_id, title, position):
    with SessionLocal() as session:
        book = session.get(Book, book_id)
        if book is None: # если запись не найдена вернется None
            print("нет такого айди")
            return "нет такого айди"

        chapter = Chapter(title=title, position=position)
        book.chapters.append(chapter)
        session.commit()


def create_paragraph_test(chapter_id, text, position):
    with SessionLocal() as session:
        chapter = session.get(Chapter, chapter_id)
        if chapter is None:
            print('нет такой главы')
            return 'нет такой главы'
        paragraph = Paragraph(text=text, position=position)
        chapter.paragraphs.append(paragraph)
        session.commit()

def read_book(book_id):
    with SessionLocal() as session:
        book = session.get(Book, book_id)
        if book is None:
            return 'нет такой книги'
        print(book.title)
        for chapter in book.chapters:
            print(chapter.title, chapter.position)


def read_chapter(chapter_id):
    with SessionLocal() as session:
        chapter = session.get(Chapter, chapter_id)
        if chapter is None:
            return 'нет такой главы'
        print(chapter.title)
        for paragraph in chapter.paragraphs:
            print(paragraph.text, paragraph.position)



test_text = "  Hello, world!\nIt's a beautiful day. — Привет!  "
read_chapter(3)

with SessionLocal() as session:
    paragraph = session.get(Paragraph, 4)
    print(paragraph.text == test_text)