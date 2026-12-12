print("============Shift operators============\n")

num=int(input("Enter a number: "))
guess=int(input("Guess the double of the number: "))
double=num<<1
if double==guess:
    print(f"Your guess was right! its {double}")

else:
    print(f"Your guess was wrong. It was {double}")

print("\nMultiplication by 4: ")
guess1=int(input("Guess what the number times 4 is: "))
four=num<<2
if four==guess1:
    print(f"Your guess was right! its {four}")

else:
    print(f"Your guess was wrong. It was {four}")

print("\nDivision by 2: ")
guess2=int(input("Enter you guess of number by two: "))
bytwo=num>>1
if bytwo==guess2:
    print(f"Your guess was right! its {bytwo}")

else:
    print(f"Your guess was wrong. It was {bytwo}")