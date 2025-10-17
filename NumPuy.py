import time
import numpy as np


"""
import numpy as np
import time
myList = [3,123,14,4325,2345,234]

#Створення масиву NumPy
myNumPy = np.array([4,15,15,2,6,26,26])

print(type(myList))
print(type(myNumPy))


Size = 1000000

testList = list(range(Size))
testNp = np.arange(Size)

timer = time.time()
sum(testList)

print(f"Time: {time.time()-timer}")

timer = time.time()
np.sum(testNp)
print(f"Time: {time.time()-timer}")
"""


"""
#Створення масиву NumPy
myNumPy = np.array([4,15,15,2,6,26,26])

Створення масиву розміром 13ел. заповнені 0
test1 = np.zeros(13)

Створення масиву розміром 13ел. заповнені 1
test2= np.ones(13)

Створення масиву певного розміру з конкретними значеннями
test2= np.full((3,3),12)

Створення масиву (послідовність)
test3 = np.arange(4)
test3 = np.arange(4,10+1)
test3 = np.arange(4,10+1,2)

test3 = np.linspace(0,100,5)
print(test3)

print("___________________________________________")

test3 = np.linspace(0,1)
print(test3)

myNp = np.arange(15)
print(myNp + 10)
print(myNp * 2)

for i in myNp:
    print(i)

for i in range(len(myNp)):
    print(myNp[i])

testNp = np.array([[2,3], [4,5], [6,7]])
for i in range(testNp.shape[0]):
    for j in range(testNp.shape[1]):
        print(testNp[i, j] )
"""

# task1 = np.array([3,4,14,14,1,4])
# print(task1)
#
# task2 = np.ones(10)
# print(task2)
# task3 = np.zeros(10)
# print(task3)

# task4 = np.random.randint(0, 50, 10)
# print(task4 * 3)
# print(task4 + 5)
# print(task4[0])
# print(task4[9])
# print(task4[2:4])

# task5 = np.random.randint(0, 100, size=(3, 3))
# print(task5)
#
# for i in range(task5.shape[0]):
#     for j in range(task5.shape[1]):
#         print(f"Element: [{i}, {j}] = {task5[i][j]}")
#
# print(f"First line {task5[0]}")
# print(f"Last line {task5[-1]}")
# task5 += 10
# for i in range(task5.shape[0]):
#     for j in range(task5.shape[1]):
#         print(f"Element + 10: [{i}, {j}] = {task5[i][j]}")

# task6 = np.random.randint(0, 100, 20)
#
# print(np.max(task6))
# print(np.min(task6))
# print(np.mean(task6))
# num = np.mean(task6)
# print(task6[task6>num])



# testNp1 = np.random.randint(1,1000,10)
# print(testNp1)
# print(np.sum(testNp1 > 600))
# print(testNp1 >700)
# print(np.any(testNp1>650))
# print(np.all(testNp1>650))
"""
np.max()
np.min()

np.mean()
np.argmax()
np.argmin()
"""
# print(np.mean(testNp1))
# print(np.sum(testNp1)/10)
# print(np.std(testNp1))
# print(np.median(testNp1))

"""
______________________Home Work 16.10_______________
"""
# 1
num = np.array([12, 45, 7, 34, 23, 56, 89])
print(num)
num2 = np.zeros(10);
print(num2)
num3 = np.ones(10);
print(num3)
# 2
num4 = np.arange(5, 16)
print(num4)
changes = num4 * 2 + 5
print(changes)
print(num4[0])
print(num4[-1])
print(num4[2 : 6])
# 3
matrix = np.arange(1, 10).reshape(3, 3)
print("Matrix")
print(matrix)
print(f"First line: {matrix[0]}")
print(f"Last column: {matrix[:, 1]}")
changes_matrix = matrix + 150
print(changes_matrix)
# 4
arr5 = np.random.randint(1, 1000, size=10)
print(f"Random: {arr5}")
more_500 = arr5[arr5 > 500]
print(f"All elements more 500: {more_500}")
count_more_600 = np.sum(arr5 > 600)
print(f"Number of elements more than 600: {count_more_600}")
any_700 = np.any(arr5 > 700)
print(f"Have a number greater than 700: {any_700}")
all_num_more_650 = np.all(arr5 > 650)
print(f"All numbers greater than 650: {all_num_more_650}")
max_num = np.max(arr5)
print(f"Max number: {max_num}")
min_num = np.min(arr5)
print(f"Min number: {min_num}")
mean_num = np.mean(arr5)
print(f"Mean number: {mean_num}")
median_num = np.median(arr5)
print(f"Median number: {median_num}")
std_num = np.std(arr5)
print(f"Standard deviation: {std_num}")
max_index = np.argmax(arr5)
print(f"Max index: {max_index}")
min_index = np.argmin(arr5)
print(f"Min index: {min_index}")
# 5
my_array = np.random.randint(1, 100, size=20)
print(f"My array: {my_array}")
mean_array = np.mean(my_array)
print(f"Mean array: {mean_array}")
array_min = my_array[my_array < mean_array]
print(f"Less than mean array: {array_min}")

start_loop = time.time()
sum_loop = 0
for i in my_array:
    sum_loop += i
end_loop = time.time()
print(f"Start time sum loop: {start_loop}, end time sum loop: {end_loop-start_loop}, difference time = {end_loop-start_loop-end_loop:.8f}" )
start_np = time.time()
sum_np = np.sum(my_array)
end_np = time.time()
print(f"Start time np sum: {start_np}, end time np sum: {end_np-start_np}, difference = {end_np-start_np:.8f}")


