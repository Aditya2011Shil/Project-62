def reverse_binary(n):
    b = bin(n)[2:]      # binary convert
    rb = b[::-1]        # reverse
    return int(rb, 2)   # back to decimal

num = int(input("Enter number: "))
print(reverse_binary(num))
