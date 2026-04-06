num = input("Expression: ").split()
x, y, z = num

match y:
    case "+": 
        print(float(x) + float(z))
    case "-":
        print(float(x) - float(z))
    case "*":
        print(float(x) * float(z))
    case "/" if float(z) != 0:
        print(float(x) / float(z))

#if y == "+":
#    print(float(x) + float(z))
#elif y == "-":
#    print(float(x) - float(z))
#elif y == "*":
#    print(float(x) * float(z))
#elif y == "/" and float(z) != 0:
#    print(float(x) / float(z))
