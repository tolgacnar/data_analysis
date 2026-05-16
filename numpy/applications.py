import numpy as np
#1
print("\nCREATING ARRAY\n")
nm_series=np.array([10,15,30,45,60])
print(nm_series)
#2
print("\narange\n")
nm_array=np.arange(5,15)
print(nm_array)
#3
print("\narange between\n")
nm_between=np.arange(50,100,5)
print(nm_between)
#4 
print("\n zeros\n")
nm_null=np.zeros(10)
print(nm_null)
#5
print("\n creating array with equal intervals \n")
nm_ran=np.linspace(0,100,5)
print(nm_ran)
#6
print("\n random integers")
nm_rand=np.random.randint(10,30,5)
print(nm_rand)
#7
print("\n random integers between 1 and -1")
nm_rand=np.random.randn(10)
print(nm_rand)

#8
print("\n random integers and reshaping")
result =np.random.randint(10,50,15)
result=result.reshape(3,5)
print("\nRESHAPE\n")
print(result)
print("summing the matrix")
sum=result.sum()
print("\nSUM OF ALL THE ELEMENTS\n")
print(sum)

print("\n")
print("summing the columns")
sum=result.sum(axis=1)
print("\nSUM ALONG AXIS 1\n")
print(sum)
print("summing the rows")
sum=result.sum(axis=0)
print("\nSUM ALONG AXIS 0\n")
print(sum)
print("finding max and min terms")
maxim=result.max()
min=result.min()
print(min)
print(maxim)

print("mean of max and min terms")
print((maxim+min)/2)
print("mean of all the elements")
print(result.mean())
print("position of min term")
minarg=result.argmin()
maxarg=result.argmax()
print(minarg)
print("position of max term")
print(maxarg)

print("slicing")
result1= np.arange(10,20)
print(result1[0:3])
print(result1[::-1])

print("accessing one value")
print(result[0])

print("finding element on the 2nd row and 3th column")
print(result[1,2])

print("finding all the elements of the first row")
print(result[:,0])

print("squaring the matrix")
result=result**2
print(result)

result=np.arange(-50,50)
result=result[((result%2==0) & (result>0))]
print(result)