input("First set bit means the rightmost 1 in the binary number. Press Enter ")
print(" 15 -> binary:", bin(15)[2:])
print(" 20 -> binary:", bin(20)[2:])

n = int(input("Enter a number(try 8 and 14): "))
input("Watch bits drop until; the first set bit(1) appears. Now, Press Enter ")

temp = n
pos = 0 
while temp > 0:
    print(" binary:", bin(temp)[2:], "last bit:", temp & 1)
    
    if temp & 1:
        break 
    pos += 1 
    temp >>= 1
print(" first set bit in", n, "is at position", pos)