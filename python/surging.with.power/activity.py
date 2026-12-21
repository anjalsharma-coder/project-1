input("n & (n-1), if the number is a power of 2, the answer should always be 0. Press Enter")
print(" 12 & 11 = ", 12 & 11, " binary:", bin(12 & 11)[2:])
print(" 8 & 7 =", 8 & 7)

n = int(input("Enter a number: "))
guess = input("Is " + str(n) + " a power of 2? (yes/no): ")
input("Power of 2: n & (n-1) == 0, it means only one bit is ON. Press Enter ")
if n > 0 and (n & (n - 1)) == 0:
    print(" ", n, " binary:", bin(n)[2:], "power of 2: yes")
    print("your guess:", guess)
else:
    print(" ", n, " binary:", bin(n)[2:], " power of 2: no")
    print("your guess:", guess)