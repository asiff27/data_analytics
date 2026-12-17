# def my_car(age):

#     if age > 90:
#         print("You are an older citizen")

#     elif age >= 18:
#         print(age, "is eligible for voting")

#     else:
#         print("Not eligible to vote")


# age = int(input("Enter your age: "))
# my_car(age)
# def my_class(case):
#     a=int(input("Enter A number:"))
#     b=int(input("Enter B number:"))
#     match case:
#         case "+":
#             print("Addition",a+b)
#         case "-":
#              print("Subtraction",a-b)
        
#         case "*":
#              print("Multiplication",a*b)
#         case "_":
#             print("invalid")
# option=input("Enter your option:")
# my_class(option)
    
#cars = ["thar", "benz", "audi"], 
#for i in range(1,100)
#for i in cars:
   # print(i)
   
# def fruit_item():
#     fruits=["Apple","Banana","Grape","Mango","Pineapple","Dragonfruit","Strawberry","Orange"]
#     for i in fruits:
#         if i[0]=="B" or i[0]=="G":
#             continue
#         print(i)
#         print("**********************************************************************************")
#        # break
# fruit_item()

# class operator:
#     def __init__(opr,a,b):
#         opr.a=a
#         opr.b=b
#     def addition(opr):
#         print("Adittion:",opr.a+opr.b)
#     def subtraction(opr):
#         print("subtraction:",opr.a-opr.b)
#     def multiplication(opr):
#         print("multiplication:",opr.a*opr.b)
# rrr=operator(10,2)
# rrr.addition()
# rrr.subtraction()
# rrr.multiplication()

class sports:
    def __init__(player,name):
        player.name=name
    def batsman(player):
        print("Batsman_name:",player.name)
p1=sports("virat")
p2=sports("rohit")
p3=sports("dhoni")
p1.batsman()
p2.batsman()
p3.batsman()



    
            
    


