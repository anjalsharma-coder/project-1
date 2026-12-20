input("XOR all numbers, the odd one stays. Press Enter ")
print(" list: [4,5,4,5,8]")
print(" odd-occuring:", 4^5^4^5^8)

n = int(input("Enter a number(try 7 or 11): "))
nums = [5, 3, n, 5, 3,]
guess = input("Which number in " + str(nums) + "appears once? ")
result = 0
for x in nums:
    result ^= x
input("XOR cancels the pairs. Press Enter ")
print(" list:", nums, " oddnumber:", result, "your guess:", guess)