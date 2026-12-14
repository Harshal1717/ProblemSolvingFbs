#=---------------Read Mode in FIle Handling-----------------------#
# f=open("abc.txt",'r')#r mode is for read
# # d=f.read()
# # d=f.readline()
# d= f.readlines()
# print(d)

#--------------Write mode in file handling-------------------#

f=open("abc.txt",'w') # here it deltes the data which is present in abc.txt after run this code however if we want to create ne file we can just wite it here isntead of abc.txt as abcd.txt
f.write("We are from FBS\n")
f.writelines(["We are from Pune\n","We works as an Data Analyst at FBS"])

f=open("abcd.txt",'w')
f.write("This is how we camn create new file")

##If we do notwant to  delete previous data and add new data we use "Append function"

f=open("abcd.txt",'a')
f.write("\nThis is from append function. New data added successfully without deleting previous one ")

#---------------- with open ---------------------
# with open("abc.txt", 'r') as f:
#     print(f.read())


#------Exception handling -------#
try:
   with open("abc.txt", 'r') as f:
    print(f.read())
except Exception as e:
  print(e)