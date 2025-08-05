file=open("sample1.txt","r")
'''for line in file:
      print(line.strip())'''
data=file.read()
print(data)
file.close()