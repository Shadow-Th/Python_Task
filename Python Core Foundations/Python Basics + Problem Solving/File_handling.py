'''file = open('example.txt', 'r')
content = file.read()
print(len(content.split()))
line_count = len(content.splitlines())
print(line_count)'''

file=open('example.txt','r')
content =file.read()
if content is None:
    print("File is empty")
space = 0
newline = 1
for i in range(len(content)):
    if content[i]==" ":
        space +=1
    elif content[i]=="\n":
        newline +=1
        space +=1
print(space, newline)