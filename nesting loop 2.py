string = input("please enter your own word ")
c=input("enter the character")
i=0 
count=0
while i < len(string):
    if string [i]==c:
        count=count+1
    i=i+1
print("character has ocured ",count)