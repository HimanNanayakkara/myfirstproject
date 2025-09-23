tuple1=("Colombo","New york","Manchester","Madrid","Madeira")
print (tuple1[1])

dic1={
    "name":"Lamine Yamal",
    "age": 17,
    "marks": {
        "Science": 25, "Maths":60, "Music":90
    }
}
print (dic1)

set1={1,2,2,2,2,5,5,5,4,4,46,6,64,5,4,6,}
print(set1)

def factorial (num):
    """ 
    this function calculate the factorial of a number
    """
    fac=1
    for i in range (1,num+1):
        fac= fac *i
    return fac
fact =factorial (3)
print(fact)

import random as r
x=r.randint(1, 6)
print("your dice roll is", x)

file=open("exercise.txt","w")
file.write("hjbawdawbdhbhasdnj\n")
file.write("hjbawdawbdhbhasdnjnZJZJS<Nj\n")
file.write("hjbawdawbdhbhasm,mb,mndnj\n")
file.close()
