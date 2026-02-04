attempts = 0
while attempts < 5:
    username = input("Username: ")
    password = input("Password: ")

    if username == "python" and password == "rules":
        print("Welcome")
        break

    attempts += 1

if attempts == 5:
    print("Access denied")