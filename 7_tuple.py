# # кортеж

# numbers = (1,2,3,4,5)
# print(numbers)
# print(numbers[0])
# print(numbers[2])
# print(numbers[-1])
# print(numbers[2:])
# # numbers[0] = 10 # не поддерживает перезапись

# one = (1, )
# print(one)
# print(type(one))

# print(1 in numbers)
# print(10 in numbers)

# print(numbers.count(10))
# print(numbers.count(1))
# print(numbers.index(1))

# for number in numbers:
#     print(numbers)


# for i in range(len(numbers)):
#     print(i, numbers[i])


# nums = [1,2,3,4,5]
# tuple_nums = list(tuple(nums))
# print(type(tuple_nums))
# print(tuple_nums)

# person = ("nikita", 18, "NIKWARWAR")
# name, age, nikname = person
# print(name)
# print(age)
# print(nikname)


results = (12.5, 11.8, 13.2, 10.9, 12.1, 11.5)

best_result = min(results)
print("л:", best_result)

worst_result = max(results)
print("х:", worst_result)

total_time = 0
for res in results:
    total_time += res
average_time = total_time / len(results)
print("св:", average_time)

fast_count = 0
for res in results:
    if res < 12:
        fast_count += 1
print("быстрее 12 сек:", fast_count)



numbers = (2, 5, 3, 2, 7, 5, 8, 2, 9, 5)

checked = []

for num in numbers:
    if numbers.count(num) > 1 and num not in checked:
        print(f"Число {num} повторяется {numbers.count(num)} раз")
        checked.append(num)
