# Sprint_4
# Тесты для класса BooksCollector

## Тесты метода add_new_book
- `test_add_new_book_add_two_books` — проверка добавления двух новых книг

## Тесты метода set_book_genre
- `test_set_book_genre` (параметризованный) — проверка установки жанра для книг

## Тесты метода get_book_genre
- `test_get_book_genre_new_books_without_genres` (параметризованный) — проверка получения жанра новых книг (должен быть пустым)

## Тесты метода get_books_genre
- `test_get_books_genre_without_books` — проверка получения словаря книг, когда книг нет
- `test_get_books_genre_with_two_books` — проверка получения словаря с двумя книгами

## Тесты метода get_books_with_specific_genre
- `test_get_books_with_specific_genre_books_without_genre` — проверка получения книг по жанру, когда у книг нет жанров
- `test_get_books_with_specific_genre_with_nonexist_genre` — проверка получения книг по несуществующему жанру
- `test_get_books_with_specific_genre_two_books_with_genre` (параметризованный) — проверка получения книг по жанру, когда книги имеют жанры

## Тесты метода get_books_for_children
- `test_get_books_for_children_genre_check_one_book_for_children` — проверка, что книга с жанром без возрастного рейтинга попадает в список для детей
- `test_get_books_for_children_books_not_for_children` — проверка, что книги с возрастным рейтингом не попадают в список для детей

## Тесты метода get_list_of_favorites_books
- ` def test_get_list_of_favorites_books_with_two_books` - проверка получения списка избранного с добавлением двух книг
- `test_get_list_of_favorites_books_without_books` — проверка получения списка избранного, когда книг нет

## Тесты метода add_book_in_favorites
- `test_add_book_in_favorites_two_books` (параметризованный) — проверка добавления книг в избранное
- `test_add_book_in_favorites_with_nonexists_book_name` — проверка добавления несуществующей книги в избранное (не должна добавляться)

## Тесты метода delete_book_from_favorites
- `test_delete_book_from_favorites_delete_two_books` (параметризованный) — проверка удаления книг из избранного

