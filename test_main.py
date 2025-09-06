import pytest
from main import BooksCollector

class TestBooksCollector:

    # 1. добавляем новую книгу
    @pytest.mark.parametrize("book_name", [
    "И",
    "Гроза",
    "И" * 40
])
    def test_add_new_book_with_valid_name(self, collector, book_name):
        collector.add_new_book(book_name)
        assert book_name in collector.get_books_genre()
        assert collector.get_book_genre(book_name) == ''


    @pytest.mark.parametrize("book_name", [
    "",
    "И" * 41,
])
    def test_add_new_book_with_not_valid_name(self, collector, book_name):
        collector.add_new_book(book_name)
        assert book_name not in collector.get_books_genre()


    def test_add_new_book_duplicate(self, collector):
        book_name = "Три товарища"
        collector.add_new_book(book_name)
        collector.add_new_book(book_name)
        assert list(collector.get_books_genre().keys()).count(book_name) == 1


    # 2. устанавливаем книге жанр
    @pytest.mark.parametrize("initial_genre, set_genre", [
    ("", "Фантастика"),
    ("", "Ужасы")
])
    def test_set_book_genre_for_existing_book_with_valid_genre(self, collector, initial_genre, set_genre):
        book = "Сияние"
        collector.add_new_book(book)
        assert collector.get_book_genre(book) == initial_genre
        collector.set_book_genre(book, set_genre)
        assert collector.get_book_genre(book) == set_genre


    @pytest.mark.parametrize("book_name, genre", [
    ("Неизвестная книга", "Фантастика"),
    ("Книга1", "Лирика"),
])
    def test_set_book_genre_no_change_when_book_absent_or_genre_invalid(self, collector, book_name, genre):
        collector.add_new_book("Книга1")
        collector.set_book_genre(book_name, genre)
        if book_name in collector.get_books_genre():
            assert collector.get_book_genre(book_name) == ''
        else:
            assert collector.get_book_genre(book_name) is None


    # 3. получаем жанр книги по её имени
    @pytest.mark.parametrize("book_name", ["Марсианские хроники", "Солярис"])
    def test_get_book_genre_for_existing_book_returns_correct_genre(self, collector, book_name):
        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, "Фантастика")
        assert collector.get_book_genre(book_name) == "Фантастика"


    def test_get_book_genre_for_unknown_book_returns_none(self, collector):
        assert collector.get_book_genre("Неизвестная книга") is None


    # 4. выводим список книг с определённым жанром
    def test_get_books_with_specific_genre_returns_books(self, collector):
        books = {
        "Марсианин": "Фантастика",
        "Дневник Бриджит Джонс": "Комедии",
        "Сенсация": "Комедии",
        "Ребенок Розмари": "Ужасы"
    }
        for book, genre in books.items():
            collector.add_new_book(book)
            collector.set_book_genre(book, genre)
        res = collector.get_books_with_specific_genre("Комедии")
        assert set(res) == {"Дневник Бриджит Джонс", "Сенсация"}


    def test_get_books_with_specific_genre_for_unknown_genre_returns_empty(self, collector):
        collector.add_new_book("Марсианин")
        collector.set_book_genre("Марсианин", "Фантастика")
        res = collector.get_books_with_specific_genre("Автобиография")
        assert res == []


    def test_get_books_with_specific_genre_if_no_books_returns_empty(self, collector):
        res = collector.get_books_with_specific_genre("Фантастика")
        assert res == []


    # 5. получаем словарь books_genre
    def test_get_books_genre_returns_dict(self, collector):
        collector.add_new_book("Лунный камень")
        collector.set_book_genre("Лунный камень", "Детективы")
        assert collector.get_books_genre() == {"Лунный камень": "Детективы"}


    # 6. возвращаем книги, подходящие детям
    def test_get_books_for_children_returns_only_books_without_age_rating(self, collector):
        books = {
        "Малыш и Карлсон": "Мультфильмы",
        "Хроники Нарнии": "Фантастика",
        "Сайлент Хилл": "Ужасы",
        "Десять негритят": "Детективы"
    }
        for book, genre in books.items():
            collector.add_new_book(book)
            collector.set_book_genre(book, genre)
        res = collector.get_books_for_children()
        assert set(res) == {"Малыш и Карлсон", "Хроники Нарнии"}


    def test_get_books_for_children_no_suitable(self, collector):
        collector.add_new_book("Оно")
        collector.set_book_genre("Оно", "Ужасы")
        collector.add_new_book("Тринадцать")
        collector.set_book_genre("Тринадцать", "Детективы")
        res = collector.get_books_for_children()
        assert res == []


    #7. добавляем книгу в Избранное
    def test_add_book_in_favorites_with_existing_book(self, collector):
        book = "Записки о Шерлоке Холмсе"
        collector.add_new_book(book)
        collector.add_book_in_favorites(book)
        assert book in collector.get_list_of_favorites_books()


    def test_add_book_in_favorites_book_not_in_collection_fails(self, collector):
        book = "Неизвестная книга"
        collector.add_book_in_favorites(book)
        assert book not in collector.get_list_of_favorites_books()


    def test_add_book_in_favorites_prevents_duplicate(self, collector):
        book = "Этюд в багровых тонах"
        collector.add_new_book(book)
        collector.add_book_in_favorites(book)
        collector.add_book_in_favorites(book)
        favorites = collector.get_list_of_favorites_books()
        assert favorites.count(book) == 1
    

    # 8. удаляем книгу из Избранного
    def test_delete_book_from_favorites_existing_book_removes(self, collector):
        book = "Белые ночи"
        collector.add_new_book(book)
        collector.add_book_in_favorites(book)
        collector.delete_book_from_favorites(book)
        assert book not in collector.get_list_of_favorites_books()


    def test_delete_book_from_favorites_if_book_absent_no_error(self, collector):
        book = "Неизвестная книга"
        collector.delete_book_from_favorites(book)
        assert collector.get_list_of_favorites_books() == []


    # 9. получаем список Избранных книг
    def test_get_list_of_favorites_books_returns_exact_favorites_list(self, collector):
        books = ["Мы", "Тайна Третьей планеты"]
        for book in books:
            collector.add_new_book(book)
            collector.add_book_in_favorites(book)
        assert collector.get_list_of_favorites_books() == books