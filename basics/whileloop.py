run=True
while run:
    try:
        marks=int(input("enter marks :"))
    except ValueError:
        print("invalid input, integers only")
        continue #prompt user to enter marks again

    if(marks>=70):
         print ("A")
    elif (marks>=65):
         print("B")
    elif(marks>=40):
         print("C")
    else:
        print("F")     

    #get a input to continure the loop
    choice=input("doyou want to continue the loop(yes/no) :").strip().lower()
    if choice == "no":
        print("bye,ending the loop")
        run=False