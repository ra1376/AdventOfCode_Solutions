'''
--- Day 1: Dusty Shed ---
'''
import math
#loaded all the common IDs to a file
with open("data_val.csv", "r") as file:
    #print(file.read())  # Print the contents of the file
    # Splits by any whitespace (spaces or newlines) and converts to int
    numbers = [int(num.strip()) for num in file.read().strip().split()]

dict_list = {}
for num in numbers:
    if num in dict_list:
        dict_list[num] += 1
    else:
        dict_list[num] = 1
#print(dict_list)

asc = dict(sorted(dict_list.items(), key=lambda x: x[1], reverse=True))
#get 3 first numbers
most_common = list(asc.keys())[:3]
#print(most_common)
total = math.prod(most_common)
print(total)