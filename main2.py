#sum of natural no 1+2+3+4+5+6+7+8+9+10=55#input an integer value 
n = int(input("Enter the number whose sum you want to find: "))
sum=0

#Iterates for n+1 times: i=1 to n+1
for i in range(1, n+1): 
  sum = sum+i
  print("\nSum =", sum)



#Input the value of terms
n = int(input("Enter the value of terms: "))

sum = 0  #initialise
i = 1  #initialise
while i<=n: #loop will run from 1 to n
  sum = sum+i
  i = i+1

print("\nSum =", sum)
