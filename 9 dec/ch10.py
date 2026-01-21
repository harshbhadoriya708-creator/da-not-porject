





print("1.add","2.sub","3.mul","4.div", "5.exit" , sep = "/n" )
choice =int(input("enter your choice"))

match choice:
    case 1:
        a=int(input("enter a"))
        b=int(input("enter b"))
        print("addition is",a+b)

        # case 2:
        # a=int(input("enter a"))
        # b=int(input("enter b"))
        # print("subtraction is",a-b)
    case 3:
        a=int(input("enter a"))
        b=int(input("enter b"))

        print("multiplication is",a*b)
    case 4:
        a=int(input("enter a"))
        b=int(input("enter b"))
        print("division is",a/b)
 




