import pytest

from main import BooksCollector

@pytest.fixture
def add_two_books():
    collector = BooksCollector()
    collector.add_new_book('Гордость и предубеждение и зомби')
    collector.add_new_book('Что делать, если ваш кот хочет вас убить')
    return collector

@pytest.fixture
def two_books_with_genre(add_two_books):
    add_two_books.set_book_genre('Гордость и предубеждение и зомби', 'Ужасы')
    add_two_books.set_book_genre('Что делать, если ваш кот хочет вас убить', 'Комедии')
    return add_two_books

@pytest.fixture
def books_not_for_children(add_two_books):
    add_two_books.set_book_genre('Гордость и предубеждение и зомби', 'Ужасы')
    add_two_books.set_book_genre('Что делать, если ваш кот хочет вас убить', 'Детективы')
    return add_two_books

