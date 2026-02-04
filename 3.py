numbers = []
while True:
    user_input = input("Enter")
    if user_input == "":
        break
    try:
        numbers.append(float(user_input))
    except ValueError:
        pass

topNum =  numbers[0]
bottomNum = numbers[0]
for i in numbers:
    if i > topNum:
        topNum = i
    elif bottomNum > i:
        bottomNum = i

print(topNum)
print(bottomNum)