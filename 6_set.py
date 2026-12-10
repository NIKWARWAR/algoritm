# numbers = {1,2,3,3,4,5,5}
# nums = set()
# print(numbers)
# print(nums)

# numbers.add(6)
# print(numbers)
# numbers.remove(5)
# print(numbers)
# numbers.discard(7)
# print(numbers)
# print(7 in numbers)

# # операции над пножествами

# a = {1,2,3,4}
# b = {3,4,5,6}
# # обьединение
# print(a | b) # 
# print(a & b) # пересечение
# print(a - b) # разность
# print(a ^ b) # симетрическая разность

# group_a = {"Алексей", "Иван", "Мария", "Олег", "Анна"}
# group_b = {"Мария", "Олег", "Дмитрий", "Анна", "Елена"}
# print(group_a & group_b)
# print(group_a - group_b)
# print(group_a | group_b)
# print(group_a ^ group_b)


# monday = {101, 102, 103, 105, 108, 110}
# tuesday = {102, 103, 104, 108, 109, 110}
# print(monday & tuesday)
# print(monday - tuesday)
# print(monday | tuesday)
# print(monday ^ tuesday)



# products = {
#     "телефон": 30000,
#     "ноутбук": 60000,
#     "наушники": 5000,
#     "мышь": 1500
# }

# for key, value in products.items():
#     print(key, "-", value)

# products["монитор"] = 20000
# products["наушники"] = 4500
# del products["мышь"]

# total = 0
# for value in products.values():
#     total += value
#     print("Посчитать общую стоимость всех товаров - ", total)



# contacts = {
#     "Иван": "203846508267508",
#     "Александр": "9874597294",
#     "Мария": "9384590923847"
# }

# name = input("введите имя контакта: ")

# if name in contacts:
#     print("номер телефона:", contacts[name])
# else:
#     print("контакт не найден.")

#     answer = input("хотите добавить этот контакт?: ")
#     if answer == "да":
#         phone = input("ведите номер телефона: ")
#         contacts[name] = phone
#         print("контакт добавлен")
#     elif answer == "нет":
#         print("как хочешь")
    
# print(contacts)