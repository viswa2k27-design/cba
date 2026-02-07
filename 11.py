# # pyth
# # even_numbers = []
# # odd_numbers = []
# #
# #
# # for num in numbers:
# #     if num % 2 == 0:
# #         even_numbers.append(num)
# #     else:on tuple list
# numbers = (10, 201, 22, 37, 100, 999, 87, 351)
#
#
#         odd_numbers.append(num)
#
#
# print("Even numbers list:", even_numbers)
# print("Odd numbers list:", odd_numbers)

## 1. Lists

numbers = (10, 201, 22, 37, 100, 999, 87, 351)

even_numbers = [n for n in numbers if n % 2 == 0]
odd_numbers = [n for n in numbers if n % 2 != 0]

print(even_numbers)
print(odd_numbers)
