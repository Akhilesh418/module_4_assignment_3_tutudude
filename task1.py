#Calculate Factorial Using a Function 
def fact(a):
   if a==0 or a==1:
      return 1
   else:
      b= a*fact(a-1)
      return b 
num = int(input("Enter a number: "))
result = fact(num)
print("Factorial of",num,"is",result)
