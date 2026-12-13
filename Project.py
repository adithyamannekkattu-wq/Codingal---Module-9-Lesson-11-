print("Bitwise Swap Challenge")

print("\n\nSwapper:\n")
print(f"a=5 b=9")
a=5
b=9
a^=b
b^=a
a^=b
print(f"After swapping: a={a} b={b}\n\n")

print("Detection of signs: \n")
num1=int(input("Enter a number"))
num2=int(input("Enter a number: "))

if num1^num2<0:
    print("These numbers have opposite signs")

else:
    print("These numbers do not have opposite signs")

print("Multiplying by two: \n")
num=int(input("Enter a number: "))
double=num<<1
print(f"The double of {num} is {double}\n\n")

print("Dividing by two: \n")
num=int(input("Enter a number: "))
bytwo=num>>1
print(f"{num}/2 is {bytwo}")