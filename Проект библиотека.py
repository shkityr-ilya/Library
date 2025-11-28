class Library:
    def __init__(self, name, author, year):
        try:
            if not isinstance(author, str):
                raise ValueError('Строка не может содержать числа')
            if not isinstance(year, int):
                raise ValueError('Строка не может содержать буквы')
            self.name = name
            self.author = author
            self.year = year
        except ValueError as e:
            print(f'❗ВНИМАНИЕ: {e}')

    def set_name(self, value):
        if not isinstance(value, str):
            raise ('Строка не может содержать числа')
        self.name = value

    def set_author(self, value):
        if not isinstance(value, str):
            raise ValueError('Строка не может содержать числа')
        self.author = value

    def set_year(self, value):
        if not isinstance(value, int):
            raise ValueError('Строка не может содержать буквы')
        self.year = value

    def __str__(self):
        return (f'\n⚠️ОБЩАЯ ИНФОРМАЦИЯ О КНИГАХ\n'
                f'Название:{self.name}\n'
                f'Автор:{self.author}\n'
                f'Год издания: {self.year}')


class Book:
    def __init__(self):
        self.book = []

    # Добавление книга
    def add_book(self):
        while True:
            name = input('Введите название книга: ').strip()
            if name:
                break
            else:
                print('❗Поле не может быть пустым')
        while True:
            author = input('Введите автора:').strip()
            if not author:
                print('❗Поле не может быть пустым')
                continue
            elif author.isalpha():
                break
            else:
                print('❗Поле не может содержать цифры')
        while True:
            year_str = input('Введите год издания:').strip()
            if not year_str:
                print('❗Поле не может быть пустым')
                continue
            else:
                try:
                    year = int(year_str)
                    break
                except ValueError:
                    print('❗Введите число')
        self.book.append(Library(name, author, year))
        print('✅ДОБАВЛЕНИЕ ПРОШЛО УСПЕШНО')

    # УДАЛЕНИ КНИГИ

    def remove_book(self):
        if not self.book:
            print('❌Список книг пуст')
            return
        else:
            for i, j in enumerate(self.book):
                print(f'{i}:{j}')
        while True:
            user_input_str = input('Введите номер книги,которую хотите удалить: ').strip()
            if not user_input_str:
                print('❗Поле не может быть пустым')
                continue
            else:
                try:
                    user_input = int(user_input_str)
                except ValueError:
                    print('❗ Введите число')
                    continue
            if user_input < 0:
                print('❗Число должно быть положительным')
                continue
            if 0 <= user_input < len(self.book):
                del self.book[user_input]
                print(f'❌Книга под № {user_input} удалена')
                break
            else:
                print(f'❗Введите номер книги от 0 до {len(self.book) - 1}')

    # ИЗМЕНЕНИЕ КНИГИ

    def rename_book(self):
        if not self.book:
            print('❌Список книг пуст')
            return
        else:
            for i, j in enumerate(self.book):
                print(f'{i}:{j}')
        while True:
            index_str = input('Введите номер книги, которую хотите изменить: ').strip()
            if not index_str:
                print('❗Поле не может быть пустым')
                continue
            else:
                try:
                    index = int(index_str)
                except ValueError:
                    print('❗Введите число!')
                    continue
                if 0 <= index < len(self.book):
                    break
                elif index < 0:
                    print('❗Число должно быть положительным')
                else:
                    print(f'Неверный выбор!Введите число от 0 до {len(self.book) - 1}')
        while True:
            user_input_str = input('\nЧТО ИМЕННО ХОТИТЕ ИЗМЕНИТЬ?\n1-Название\n2-Автора\n3-Год издания\n4-Ничего не менять\nВАШ ВЫБОР: ').strip()
            if not user_input_str:
                print('❗Поле не может быть пустым')
                continue
            else:
                try:
                    user_input = int(user_input_str)
                except ValueError:
                    print('❗Введите число')
                    continue
            if user_input < 1 or user_input > 4:
                print('❗Неверный выбор! Повторите попытку')
                continue
            if user_input == 1:
                while True:
                    new_name = input('Введите новое название книги: ').strip()
                    if not new_name:
                        print('❗Поле не может быть пустым')
                        continue
                    else:
                        self.book[index].set_name(new_name)
                        print('Название книги изменено')
                    break
                break
            elif user_input == 2:
                while True:
                    new_author = input('Введите новое название автора: ').strip()
                    if not new_author:
                        print('❗Поле не может быть пустым')
                        continue
                    elif not new_author.isalpha():
                        print('❗Поле не может содержать цифры')
                        continue
                    else:
                        self.book[index].set_author(new_author)
                        print('Название автора изменено')
                    break
                break
            elif user_input == 3:
                while True:
                    new_year_str = input('Введите новый год издания: ').strip()
                    if not new_year_str:
                        print('❗Поле не может быть пустым')
                        continue
                    else:
                        try:
                            new_year = int(new_year_str)
                            break
                        except ValueError:
                            print('❗Введите число')
                            continue
            elif user_input == 4:
                break
                self.book[index].set_year(new_year)
                print('Год издания изменен')
                break

    # НАЙТИ ГНИГУ ПО НАЗВАНИЮ
    def find_book(self):
        if not self.book:
            print('❌ Список книг пуст')
            return
        else:
            while True:
                user_input = input('Введите название книги: ').strip()
                if not user_input:
                    print('❗ Поле не может быть пустым')
                    continue

                found = False
                for i in self.book:
                    if user_input.lower() == i.name.lower():
                        print(f'✅ Книга {user_input} найдена')
                        found = True
                        break

                if not found:
                    print('❌ Книга не найдена')
                break


# ИНФОРМАЦИЯ О КНИГАХ
def info_book(self):
    if not self.book:
        print('❌Список книг пуст')
        return
    else:
        for i, j in enumerate(self.book):
            print(f'{i}:{j}')


a = Book()
while True:
    print('\n---МОЯ БИБИЛОТЕКА---\n'
          '➡️1-Список книг\n'
          '➡️2-Добавить книгу\n'
          '➡️3-Удалить книгу\n'
          '➡️4-Изменить книгу\n'
          '➡️5-Найти книгу по названию\n'
          '➡️6-ВЫХОД\n')
    user_input_str = input('✔️ВЫБЕРИТЕ ДЕЙСТВИЕ: ').strip()
    if not user_input_str:
        print("❗Поле не может быть пустым")
        continue
    else:
        try:
            user_input = int(user_input_str)
        except ValueError:
            print('❗Введите число')
            continue
    if user_input < 1 or user_input > 6:
        print('❗Некорректный ввод данных! Введите число от 1 до 6')
        continue
    if user_input == 1:
        a.info_book()
    elif user_input == 2:
        a.add_book()
    elif user_input == 3:
        a.remove_book()
    elif user_input == 4:
        a.rename_book()
    elif user_input == 5:
        a.find_book()
    elif user_input == 6:
        print('ВЫХОД ИЗ ПРОГРАММЫ')
        break
    else:
        print('❗Неверная операция! Повторите попытку')
