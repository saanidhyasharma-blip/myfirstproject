while True:
    try:
        a=int(input("write the number 1:"))
        b=int(input("write the number 2:"))
        print(f"the divion of {a/b} is")
    except Exception as e:
        print(f"some error occured",e)


