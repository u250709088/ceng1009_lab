# def combine_lists(list1,list2):
#     combined = list1 + list2
#     print(combined)



# def print_common_elements(list1,list2):
#     for elem in list1:
#         if elem in list2:
#             print(elem)
#
# a = [1, 2, 3 , 4, 5]
# b = [4, 5, 6, 7, 8]
# print_common_elements(a,b)



# def check_polidrome(a_list):
#     reversed_list = []
#     for else in a_list:
#         reversed_list.insert(0, elem)
#     if a_list == reversed_list:
#         print("Polidrome")
#     else:
#         print("Not Polidrome")
#
# a = [1, 2, 3 , 2, 1]
# b = [4, 5, 6]
#
# check_polidrome(a)
# check_polidrome(b)



# def  second_largest(arr):
#     largest = max(arr)
#     second = None
#     for elem in arr:
#         if elem != largest:
#             if second == None or elem > second:
#                 second = elem
#     return second
# a = [18, 3, 8, 10, 2]
# print(second_largest(a))



# def filter_range(a_list):
#   result = []
#   for i in a_list:
#       if 10 <= i <= 50:
#          result.append(i)
#
#       result.append(num)
#   return result
# a = [3, 10, 25, 50, 72]
# print(filter_range(numbers))



# def interleavesStrings(string1, string2):
#     result = ""
#     for char in string1:
#         result += string1[i] + string2[i]
#     return result
# print(interleavesStrings("CAT", "DOG"))



# for factorial(n):
#     result = 1
#     for i in range(1, n+1):
#         result *= i
#     return result
#
# def isStrong(n):
#     total = 0
#     for digit in str(n):
#         total = total + factorial(int(digit))
#     return total == n
#
# print(isStrong(145))



# passed = 0
# failed = 0
# total = 0
# count = 0
#
# score = int(input("Enter score: "))
# while score != -1:
#     if score >= 60:
#         passed = passed + 1
#     else:
#         failed = failed + 1
#     total = total + score
#     count = count + 1
#     score = int(input("Enter score: "))
# print("Passed: ", passed)
# print("Failed: ", failed)
# if count == 0:
#     print("No scores entered")
# else:
#     print("Avarage: ", total/count)






