from app.models.base import Base
from app.models.book import Book
from app.models.chapter import Chapter
from app.models.paragraph import Paragraph

print(list(Base.metadata.tables.keys()))