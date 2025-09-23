file=open("sample.txt","a")
file.write("hello,world!2\n")
file.write("this is a sample file2.\n")
file.close()

file2=open("sample.txt", "r")
content=file2.readlines()

for line  in content:
    print(line,end="-----")
file2.close()