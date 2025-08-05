filename=input("enter the filename:")
with open(filename,'r') as file:
    text=file.read()
    letter=input("enter a char:")
    count=0
    for  char in text :
        if char==letter:
            count+=1
print(letter,"appears",count,"times in the file")
            