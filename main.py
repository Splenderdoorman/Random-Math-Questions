import random

#operator
operator = ["+", "-", "*", "/"]

print("===DAILY MATH PROBLEM===")

a = random.randint(1, 20)
b = random.randint(1, 20)
op = random.choice(operator)

print(f"Whats {a} {op} {b} = ")
user_answer = float(input("answer is: "))

if(op == "+"):
    ans = a + b
    if(user_answer != ans):
        print(False)
    else:
        print(True)
elif(op == "-"):
    ans = a - b
    if(user_answer != ans):
        print(False)
    else:
        print(True)
elif(op == "*"):
    ans = a * b
    if(user_answer != ans):
        print(False)
    else:
        print(True)
else:
    ans = a / b
    if(user_answer != ans):
        print(False)
    else:
        print(True)