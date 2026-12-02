from app.database import SessionLocal
from app.models.book import Book
from app.models.chapter import Chapter
from app.models.paragraph import Paragraph



test_book_data = {
    "title": "The Secret Garden",
    "author": "Test Author",
    "language": "en",
    "chapters": [
        {
            "title": "The Beginning",
            "position": 1,
            "paragraphs": [
                {"position": 1, "text": "Mary opened the old door."},
                {"position": 2, "text": "The garden was silent."}
            ]
        },
        {
            "title": "A New Friend",
            "position": 2,
            "paragraphs": [
                {"position": 1, "text": "A small bird sat on the wall."},
                {"position": 2, "text": "Mary smiled at the bird."}
            ]
        }
    ]
}


def create_sample_book(test_book):
    with SessionLocal() as session:

        book_title = test_book['title']
        book_author = test_book['author']
        book_language = test_book['language'] 
        book_chapters = test_book['chapters']
        book = Book(title=book_title, author=book_author, language=book_language)
        session.add(book)
        session.flush()
        book_id = book.id
        print(book_title, book_author, book_language)
        for book_chapter in book_chapters:
            chapter_title = book_chapter['title']
            chapter_position = book_chapter['position']
            chapter_paragraphs = book_chapter['paragraphs']
            chapter = Chapter(book_id=book_id, title=chapter_title, position=chapter_position)
            session.add(chapter)
            session.flush()
            chapter_id = chapter.id
            
            for chapter_paragraph in chapter_paragraphs:
                paragraph_position = chapter_paragraph['position']
                paragraph_text = chapter_paragraph['text']
                paragraph = Paragraph(chapter_id=chapter_id, position=paragraph_position, text=paragraph_text)
                session.add(paragraph)

        session.commit()
        return book_id
            

def create_sample_book_relationshps(test_book):
    with SessionLocal() as session:
        book = Book(
            title=test_book["title"],
            author=test_book["author"],
            language=test_book["language"]
        )

        for chapter_data in test_book["chapters"]:
            chapter = Chapter(
                title=chapter_data["title"],
                position=chapter_data["position"]
            )

            book.chapters.append(chapter)

            for paragraph_data in chapter_data["paragraphs"]:
                paragraph = Paragraph(
                    text=paragraph_data["text"],
                    position=paragraph_data["position"]
                )

                chapter.paragraphs.append(paragraph)

        session.add(book)
        session.commit()

        return book.id


book_id = create_sample_book_relationshps(test_book_data)
print(book_id)