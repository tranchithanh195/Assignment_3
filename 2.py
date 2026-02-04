while True:
    try:
        num = input()
        inch = float(num)
        if inch > 0:
            print(inch*2.54)
        else:
            raise ValueError
    except ValueError:
        print("Negative Value")
        quit()