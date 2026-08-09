name = input("your name:")
age =int(input("your age:")) 


if age < 13:
    print(name,"is a child")
elif age < 17:
    print(name,"is a teenager")
elif age < 64:
  print(name,"is an adult")
else :
    print(name,"is an elder")