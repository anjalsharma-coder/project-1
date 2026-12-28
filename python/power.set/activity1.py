import math

def printPowerSet(arr,n): #arr is set 
    powerSetSize = int(math.pow(2,n)) #pow = power

    for counter in range(powerSetSize):
        for j in range(n):
            if (counter & ( 1 << j)) > 0:
                print(arr[j], end=" ")
        print()

n = int(input("Enter a size of set: "))
arr = []
for i in range(n):
    arr.append(int(input("Enter element: ")))

printPowerSet(arr,n)
