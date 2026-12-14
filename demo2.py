#---------- r+mode i.e read and write mode -----------#

# f = open("abcde.txt",'r+')
# print(f.read())
# print(f.tell())
# f.seek(16)
# print(f.tell())
# f.write("\n I  AM CSK AND RCB FAN.")

#------------W+ MODE-----------------#

with open("abcdef.txt",'w+') as f:
    f.writelines(["I am good in Java","\n I am good in Python too."])
    print(f.tell())
    f.seek(0)
    d=f.read()
    print(d)

    