# циклы for while

# count = 2

# while count <= 50:
#     print(count)
#     #count = count + 1
#     count += 2



# for i in range(2, 51, 2):
#     print(i)

# for i in range (100, 9, -10):
#     print(i)

# for i in range (3, 101, 3):
#     print(i)

# break and continue

# while True:
#     number = int(input('Введитн число - '))
#     if number == 0:
#         print('Вы ввели:', number)
#         break
#     print('Вы ввели:', number)


# for i in range(1, 11):
#     if i == 5:
#         continue
#     print(i)


# while True:
#     number = 4
#     num = int(input('Введитн число - '))
#     if num > number:
#         print('Число больше')
#     elif num < number:
#         print('Число меньше')
#     else :
#         print('победа')
#     breakъ



#               1
# log = nik
# pas = 123

# log = "nik"
# pas = "123"

# while True:
#     writh_log = input("Введите логин - ")
#     writh_pas = input("Введите пароль - ")

#     if writh_log == log and writh_pas == pas:
#         print("Доступ разрешен")
#         break
#     elif writh_log == log or writh_pas == pas:
#         print("Доступ не разрешен")
#     else:
#         print("Пользователь не найден")

        
#               2
# balance = 10000  

# amount = int(input("Введите сумму для снятия: "))

# if amount <= 0:
#     print("Ошибка: сумма должна быть больше нуля.")
# elif amount > balance:
#     print("Ошибка: недостаточно средств на счёте.")
# elif amount % 100 != 0:
#     print("Ошибка: сумма должна быть кратна 100 рублям.")
# else:
#     balance -= amount
#     print(f"Выдано: {amount} руб. Остаток на счёте: {balance} руб.")



#               3

# n = int(input("Введите число n: "))
# total = 0

# for i in range(1, n + 1):
#     total += i

# print(f"Сумма чисел от 1 до {n} равна {total}")



# import random

# one = 0

# number = random.randint(1, 10)
# print(number)

# for i in range(100):
#     dice = random.randint(1, 10)
#     print('Выпало ', dice)
#     if dice == 6:
#         six += 1
#     print("значение 6 выпало", one, "раз")


# chice = random.choice(["камень","ножницы","бумага"])
# print(chice)



# wins = 0
# for i in range(5):
#     player = input("орел ли решка")
#     computer = random.choce(['орел','решка'])
#     print("выпало", computer)
#     if player == computer:
#         print('угадал')
#         wins += 1
#     else:
#         print('не угадал')
#     print('правильных ответов: ', wins)



# import random

# count_1 = 0
# count_2 = 0
# count_3 = 0
# count_4 = 0
# count_5 = 0
# count_6 = 0
# count_7 = 0
# count_8 = 0
# count_9 = 0
# count_10 = 0

# for i in range(1000):
#     number = random.randint(1, 10)
    
#     if number == 1:
#         count_1 += 1
#     elif number == 2:
#         count_2 += 1
#     elif number == 3:
#         count_3 += 1
#     elif number == 4:
#         count_4 += 1
#     elif number == 5:
#         count_5 += 1
#     elif number == 6:
#         count_6 += 1
#     elif number == 7:
#         count_7 += 1
#     elif number == 8:
#         count_8 += 1
#     elif number == 9:
#         count_9 += 1
#     elif number == 10:
#         count_10 += 1

# print("Число 1 выпало:", count_1)
# print("Число 2 выпало:", count_2)
# print("Число 3 выпало:", count_3)
# print("Число 4 выпало:", count_4)
# print("Число 5 выпало:", count_5)
# print("Число 6 выпало:", count_6)
# print("Число 7 выпало:", count_7)
# print("Число 8 выпало:", count_8)
# print("Число 9 выпало:", count_9)
# print("Число 10 выпало:", count_10)


# total_cost = 0
# expensive_count = 0

# for i in range(1, 11):
#     price = float(input(f"введите стоимость {i} покупки: "))
#     total_cost += price
#     if price > 1000:
#         expensive_count += 1

# print(f"общая стоимость покупок: {total_cost} руб")
# print(f"количество покупок дороже 1000 руб : {expensive_count}")