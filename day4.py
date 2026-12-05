# marks = 75
# if marks >= 90:
#     print("Excellent")
# elif marks >=40: 
#     print("Pass")
# else:
#     print("Fail")


age = 30
city ="Bangalore"
if age >25 and city=="Dubai":
        print("ready for dubai job")

if city =="Dubai"  or city=="Bangalore":
        print("Target city")

if not city=="Chennai":
        print("Not Chennai")

# function
def greet(name, city="manama"):
        return f"Hello {name} from {city}!"
message = greet('Paramesh')
print(message)
print(greet('Ravi', "dubai"))

def check_age(age):
        if age >=18:
                return "Adult"
        else:
                return "Minor"
print(check_age(30))
print(check_age(15))

def add_print(a , b):
        print(a + b)

def add_return(a, b):
        return a + b

x= add_print(1,3)
y= add_return(2,3)
print(y*10)


# task1
def check_result(marks):
        if marks >=75:
                return f"Distinction"
        elif marks >=40:
                return f"pass"
        else:
                return f"fail"

print(check_result(85))
print(check_result(50))
print(check_result(20))

# Task 2
def salary_check(salary , offer):
        if offer >= salary * 2:
                return f"Accept! Doubled or more 🎉"
        elif offer > salary:
                return f"Good raise"
        else:
                return f"Not worth it"

print(salary_check(1300, 2700))
print(salary_check(1300, 1800))
print(salary_check(1300, 1200))