def solve(bookings, L, R):
    busy = []

    for booking in bookings:
        for hour in range(booking[0], booking[1]):
            busy.append(hour)

    free = []
    free_from = L

    for hour in range(L, R):
        if hour in busy:
            if free_from < hour:
                free.append((free_from, hour))
            free_from = hour + 1

    if free_from < R:
        free.append((free_from, R))

    return free

print(solve([(12, 14), (9, 11), (10, 12)], 8, 16))
print(solve([(6, 9), (12, 15)], 8, 13))
print()
print("Проверка: [(10, 12), (12, 15), (18, 21)], 0, 24")
print("Ожидаемый результат: [(0, 10), (15, 18), (21, 24)]")
print()
print(solve([(10, 12), (12, 15,), (18, 21)], 0, 24))