input("XOR with 0 keeps the number. Press Enter ")
print(" 10 ^ 0 =", 10 ^ 0)
print(" 3 ^ 0 =", 3 ^ 0)

input("XOR with itself gives 0. Press Enter ")
print(" 5 ^ 5 =", 5 ^ 5)
print(" 8 ^ 8 =", 8 ^ 8)

n = int(input("Enter a number (try 5 or 7):"))

guess = input("What is 3 ^ " + str(n) + " ^ 3? ")
input("XOR cancels - 3 appears twice so it disappears. Press Enter ")
print(" 3 ^", n, "^ 3 =", 3 ^ n ^ 3, " your guess:", guess)