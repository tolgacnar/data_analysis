import numpy as np

numbers = np.array([1,2,3,4,5,6,7,8,9,10])
print(numbers)   # print the array
print("Printing the 1st element ")
print(numbers[0])  # print the first element
print("Printing the 2nd element ")
print(numbers[1])  # print the second element
print("Printing the last element ")
print(numbers[-1]) # print the last element
print("Printing elements from index 0 to 3 (exclusive of 3) ")
print(numbers[0:3]) #print the elements from index 0 to 3 (exclusive of 3)
print("Printing elements from the beginning to index 3 (exclusive of 3) ")
print(numbers[:3])  #print the elements from the beginning to index 3 (exclusive of 3)
print("Printing elements from index 3 to the end ")
print(numbers[3:])  #print the elements from index 3 to the end
print("Printing the array in reverse order ")
print(numbers[::-1]) #print the array in reverse order

numbers2 = np.array([[[1,2],[3,4]],[[5,6],[7,8]]])
print("Printing the first element of the 3d array ")
print(numbers2[0])
print("")
print("Printing the second element of the 3d array ")
print(numbers2[1])
print("Printing the element at index (0,1,1) of the 3d array ")
print(numbers2[0,1,1])
print("Printing the element at index (:,1,0) of the 3d array ")
print(numbers2[:,1,0])

print("\n general array creation \n ")
arr1= np.arange(0,10)
arr2= arr1 #reference  not copy
arr2[0]= 9999
print(arr1)
print("\n general array copy\n")
arr3= arr1.copy() #copy
arr3[0]= 1111
print(arr1)
print(arr2)
print(arr3)