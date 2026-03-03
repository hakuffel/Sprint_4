import pytest

from main import BooksCollector

class TestBooksCollector:

    name_book_1 = 'Гордость и предубеждение и зомби'
    name_book_2 = 'Что делать, если ваш кот хочет вас убить'


    def test_add_new_book_add_two_books(self, add_two_books):
        collector = add_two_books
        assert len(collector.books_genre) == 2

    @pytest.mark.parametrize('book_name, genre', [[name_book_1, 'Ужасы'], [name_book_2, 'Комедии']])
    def test_set_book_genre(self, two_books_with_genre, book_name, genre):
        assert two_books_with_genre.books_genre[book_name] == genre

    @pytest.mark.parametrize('book_name', [name_book_1, name_book_2])
    def test_get_book_genre_new_books_without_genres(self, add_two_books, book_name):
        assert add_two_books.get_book_genre(book_name) == ''

    def test_get_books_genre_without_books(self):
        collector = BooksCollector()
        assert collector.get_books_genre() == {}

    def test_get_books_genre_with_two_books(self, add_two_books):
        assert len(add_two_books.get_books_genre()) == 2

    def test_get_books_with_specific_genre_books_without_genre(self, add_two_books):
        assert add_two_books.get_books_with_specific_genre('Комедии') == []

    def test_get_books_with_specific_genre_with_nonexist_genre(self, two_books_with_genre):
        assert two_books_with_genre.get_books_with_specific_genre('Фэнтези') == []

    @pytest.mark.parametrize('book_name, genre', [[name_book_1, 'Ужасы'], [name_book_2, 'Комедии']])
    def test_get_books_with_specific_genre_two_books_with_genre(self, two_books_with_genre, book_name, genre):
        assert book_name in two_books_with_genre.get_books_with_specific_genre(genre)

    def test_get_books_for_children_genre_check_one_book_for_children(self, two_books_with_genre):
        assert self.name_book_2 in two_books_with_genre.get_books_for_children()

    def test_get_books_for_children_books_not_for_children(self, books_not_for_children):
        assert books_not_for_children.get_books_for_children() == []

    def test_get_list_of_favorites_books_without_books(self):
        collector = BooksCollector()
        assert collector.get_list_of_favorites_books() == []

    @pytest.mark.parametrize('book_name', [name_book_1, name_book_2])
    def test_add_book_in_favorites_two_books(self, two_books_with_genre, book_name):
        two_books_with_genre.add_book_in_favorites(book_name)
        assert book_name in two_books_with_genre.get_list_of_favorites_books()

    @pytest.mark.parametrize('book_name', [name_book_1, name_book_2])
    def test_delete_book_from_favorites_delete_two_books(self, two_books_with_genre, book_name):
        books = two_books_with_genre
        books.delete_book_from_favorites(book_name)
        assert book_name not in two_books_with_genre.get_list_of_favorites_books()

    def test_add_book_in_favorites_with_nonexists_book_name(self, two_books_with_genre):
        books = two_books_with_genre
        books.add_book_in_favorites('Несуществующее название')
        assert books.get_list_of_favorites_books() == []
