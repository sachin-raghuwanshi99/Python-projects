import random
import time

OPERANDS = ["+","-","*"]
MAX_VALUE = 20
MIN_VALUE = 3
TOTAL_PROBLEMS = 5

def questionGenerator():
    left = random.randint(MIN_VALUE, MAX_VALUE)
    right = random.randint(MIN_VALUE,MAX_VALUE)
    operand = random.choice(OPERANDS)

    expression = str(left) + " " + operand +  " " + str(right)
    ans = eval(expression)
    return expression,ans

wrong = 0
input("press enter to start")
print("--------------------")

start_time = time.time()

for i in range(TOTAL_PROBLEMS):
    expression, ans = questionGenerator()
    while True:
        guess = input("problem no. #"+ str(i+1) + ": " + expression + " = ")
        if guess == str(ans):
            break
        wrong += 1

end_time = time.time()
totat_time = end_time - start_time
print("--------------------")
print("nice work! you finished in", totat_time, "seconds!")