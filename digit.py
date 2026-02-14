def check():
    is_num = int(input("Type what you want here... "))
    
    try:
        val = int(is_num)
        print("Value is int")
    except ValueError:
        try:
            val = float(is_num)
            print("Value is a float")
        except ValueError:
            print("Value is a string")

check()