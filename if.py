print("if Statement")
a=11
if a==10:
    print("Hello user")
else:
    print("a is not equal to 10")

print("if-elif-esle statement")
marks = 95
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade c")
else:
    print("Fail")

print("nested  if-else statement")
num=int(input("Enter no:"))
if num>0:
    if num%2==0:
        print("Positive & even no:")
    else:
        print("Positive & odd no:")
else:
    print("No is zero or negative")
