marks = int(input("Enter your marks to get grade =>  "))

if marks >= 75:
    print("A")

elif marks >= 65 and marks <= 74:
    print("B")

elif marks >= 55 and marks <= 64:
    print("C")

elif marks >= 45 and marks <= 54:
    print("S")

else:
    print("F")

