# строки и метод строк

# name = 'Nikita'

# print(name[0])
# print(name[2])
# print(name[-1])
# print(name[-2])

# word = 'Python'
# print(word[0:2])
# print(word[2:5])
# print(word[:3])
# print(word[3:])
# print(word[::2])
# print(word[::-1])

# word = "L" + word[1:]
# print(word)


# основные методы строк
# text = 'Hello World!'
# print(text.upper())
# print(text.lower())
# print(text.capitalize())
# print(text.replace("Python", "World"))
# print(text.count("O"))
# print(text.find("Python"))

# print(text.strip())

# # функции

# print(len(text))
# print(text[len(text) - 1])

# # экранированные последовательности
# print("Hello\nWorld!")
# print("Hello\tWorld!")
# print("Hello\r World!")
# print("Hello \"World!")
# print("Hello \\World!")


# name = input("Введите ваше имя: ")

# print("Длина имени:", len(name))
# print("Первая буква:", name[0])
# print("Последняя буква:", name[-1])
# print("Имя задом наперед:", name[::-1])


# text = input("Введите предложение: ")
# clean_text = text.strip()
# lower_text = clean_text.lower()
# final_text = lower_text.replace(" ", "_")
# letter_count = lower_text.count("а")

# print("строка:", final_text)
# print("количество букв:", letter_count)


# # списки
# students = ['Дмитрий', 'Владимер', 'Давид', 'Иван']
# print(students)

# # разные типы данных в списке
# data = ["Nikita", 28, 77.4 True]

# # обращение по индексу
# print(data[0])
# print(data[1])
# print(data[-1]) # обращение к последнему элементу

# # срезы списков
# numbers = [10, 20, 30, 40, 50]

# print(numbers[1:4])
# print(numbers[:3])
# print(numbers[2:])
# print(numbers[::-1])


# проверка наличие в списке
# print(9 in nums) 
# print(90 in nums)

# # цикл + список

# students = ['Дмитрий', 'Владимер', 'Давид', 'Иван']
# for students in students:
#     print(students)

# numbers = [9,8,7,6,5,4,3,2,1]
# summa = 0
# for numbers in numbers:
#     summa += numbers
#     print(summa)

#   join - для списков
#   split - для строк
# words = ["изучаем", "питон",  "и", "алгоритмы", "онлайн"]

# text = " ".join(words)
# print(text)
# text = "".join(words)
# print(text)
# text = "-".join(words)
# print(text)

# text = text.split("он")
# print(text)