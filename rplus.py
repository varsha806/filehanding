with open("file.txt",'w+')as f:
    f.write("Hello students!!!")
    f.seek(0)
    data=f.read()
    print("previous:",data)
    new_data=data.replace("students!!!","future IT employees")
    f.seek(0)
    f.write(new_data)
    f.truncate()
with open("file.txt",'r')as f:
    print("latest:",f.read())    
