def Calculation(No1,No2):
    print("Addition is : ",No1+No2)
    print("Substraction is : ",No1-No2)
    print("Multiplication is : ",No1*No2)

def main() :
    a = 10
    b = 12.3
    c = "Jay Ganesh"

    print("a value is : ",a," with type : ",type(a)," and id : ",id(a))
    print("b value is : ",b," with type : ",type(b)," and id : ",id(b))
    print("c value is : ",c," with type : ",type(c)," and id : ",id(c))

    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Calculation(Value1,Value2)

    Name = input("Enter your Name : ")
    Age = int(input("Enter your Age : "))
    print("Hello ",Name,", You will turn ",Age+1," Next year !!")

if(__name__ == "__main__"):
    main()