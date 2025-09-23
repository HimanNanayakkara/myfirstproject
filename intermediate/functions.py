def print_student_name(name):
    """
    this function prints the name of a student
    """
    print("student name is",name)
first_name=input("enter your name :")
print_student_name(first_name)

def addnum(num1,num2=1000):
    """
    add two numbers
    """
    total=num1+num2
    return total
total=addnum(5,9)
print(total)
total=addnum(5)
print(total)
def subnum(num1,num2):
    """
    subtract two numbers
    """
    total=num1-num2
    return total
print(subnum(50,5))
print(subnum(num2=50,num1=5))