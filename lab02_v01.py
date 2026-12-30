# 2 лабораторка, 1 вариант, бронь кабинетов
# вход данные: начальные брони, у каждой свой код (кабинет, начало, конец) и список команд
# команды: book бронирует
#          cancel отменяет
#          free только проверяет пересечение между бронями в конкретном кабинете
# выход: список True\False по одному ответу на команду
# флгоритм: копируем нач брони и выполняем команды по порядку, запоминаем каждый ответ и возвращаем список

def is_free(bookings, room, start, end):
    for booking in bookings.values():
        if booking[0] == room:
            if booking[1] < end and start < booking[2]:
                return False
    return True


def process(start_bookings, commands):
    bookings = start_bookings.copy()
    answers = []
    for command in commands:
        action = command[0]

        if action == "book":
            code = command[1]
            room = command[2]
            start = command[3]
            end = command[4]

            if code not in bookings and is_free(bookings, room, start, end):
                bookings[code] = (room, start, end)
                answers.append(True)
            else:
                answers.append(False)

        elif action == "cancel":
            code = command[1]

            if code in bookings:
                bookings.pop(code)
                answers.append(True)
            else:
                answers.append(False)

        elif action == "free":
            room = command[1]
            start = command[2]
            end = command[3]
            answers.append(is_free(bookings, room, start, end))

    return answers

start1 = {"A": (21, 9, 11)}
commands1 = [
    ("book", "B", 21, 11, 12),  # True
    ("book", "C", 22, 10, 12),  # True
    ("free", 21, 10, 11),     # False
    ("cancel", "A"),            # True
    ("free", 21, 10, 11),            # True
]
result1 = process(start1, commands1)
print(result1)

start2 = {"A": (21, 9, 11)}
commands2 = [
    ("book", "B", 21, 10, 12),  # False
    ("cancel", "B"),            # False
    ("free", 21, 11, 12),       # True
]
result2 = process(start2, commands2)
print(result2)
