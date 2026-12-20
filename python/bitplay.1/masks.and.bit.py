input("Build a bit mask - put 1 at the position that the user is asking about. Press Enter")
for k in range(4):
    mask = 1 << k
    print(" bit", k, " mask:", mask, " binary:", bin(mask)[2:])

n = int(input("Enter a number:"))
guess = input("Is bit 2 of " + str(n) + " ON? (yes/no): ")
input("Check if the Nth bit is set, with the mask. Press Enter")
result = (n >> 2) & 1
if result:
    print(" ", n, " binary:", bin(n)[2:], "The position is ON your guess:", guess)
else:
    print(" ", n, "binary:", bin(n)[2:], "The position is OFF your guess:", guess)
    