#activity 1
n = int(input ("enter the number whose sum you want to find:"))
sum=0
for i in range(1,n+1):
    sum = sum+i
    print("\nsum = ", sum)


#activity 2
string = input("please enter your own string : ")
string2 = ('')
for i in string:
    string2 = i + string2
print("\nthe original string =" , string)
print("the reserved string =" , string2)


#activity3
n= int(input("enter the value of n:"))
print("number from{0} to {1}are:".format(n,1))
for i in range(n,0,-1):
    print(i)