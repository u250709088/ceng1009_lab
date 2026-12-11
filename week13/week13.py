# ages = {"Ayşe": 20, "Can":19, "Zeynep":21}
# empty = {}
# print(ages)
#
# print(ages["Ayşe"])
# for key in ages.keys():
#     print(key)
#
# for value in ages.items():
#     print(key, value)
#
# for key, value in ages.items():
#     print(key)
#
# print(ages["Can"])
#
# ages["Mehmet"] = 30
from encodings import normalize_encoding

# fruits = ["elma", "armut", "elma", "muz", "elma", "muz"]
#
# counts = {}
#
# for fruit in fruits:
#     if fruit in counts:
#         counts[fruit] += 1
#     else:
#         counts[fruit] = 1
#
# print(counts)



# def letterTable(text):
#     alphabet = "abcdefghijklmnoprstuvx"
#     count = {}
#     for ch in text.lower():
#         if ch in alphabet:
#             if ch in count:
#                 count[ch] += 1
#             else:
#                 count[ch] = 1
#     for letter in sorted(count):
#         print(letter, count[letter])
# sentence = input("Enter a sentence: ")
# letterTable(sentence)



# def letterTable(text):
#     text = text.lower()
#     for letter in "abcdefghijklmnoprstuvyzx":
#         n = text.count(letter)
#         if n > 0:
#             print(letter, n)
# letterTable("ThiS is String with Upper and lower case Letters")

# def add_fruit(inventory, fruit, quantity = 0):
#     if fruit in inventory:
#         inventory[fruit] += quantity
#     else:
#         inventory[fruit] = quantity
#
# new_inventory = {}
# add_fruit(new_inventory, "strawberries", 10)
# print("strawberries" in new_inventory)
# print(new_inventory)

# add_fruit(new_inventory, "bananas")
# for key, value in new_inventory.items():
#     print(key, value)

# def translator(sentence):
#     pirate = {"sir": "matey", "hotel": "fleabag inn",
#               "student": "swabbie", "boy": "matey",
#               "madam": "proud beauty",
#               "professor": "foul blaggart", "hello": "avast",
#               "students": "swabbies"}
# result = []
# for word in sentence.split():
#     if word in pirate:
#         result.append(pirate[word])
#     else:
#         result.append(word)
#
#     return " ".join(result)
# print(translator("hello there students"))



# grades = {"Ayşe": [85, 92, 78], "Mehmet": [55, 61, 48],
#  "Zeynep": [90, 88, 95], "Can": [70, 65, 80]}
#
# def avarage(scores):
#     total = 0
#     for score in scores:
#         total += scores[score]
#     return total / len(scores)
#
# def getGrade(mark):
#     if mark >= 90:
#         return "A"
#     elif mark >= 80:
#         return "B"
#     elif mark >= 70:
#         return "C"
#     elif mark >= 60:
#         return "D"
#     else:
#         return "F"
#
# def topStudents(scores):
#     best = none
#     for name in scores:
#         if best is None or avarage(scores[name]) > avarage(scores[best]):
#             best = name
#     return best
# report(Grades(grades)
#
# def reportGrades(grades):
#     for name in grades:
#     avg = avarage(grades[name])
#     print(name, round(avg, 1), getGrade(avg))



