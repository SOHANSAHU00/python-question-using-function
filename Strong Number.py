#WRITE A FUNCTION TO CHECK N UMBER IS sTRONG OR NOT.


def Factorial(num,fact=1):
    for val in range(1,num+1):
        fact*=val
    return fact
def Strong(num,sum=0):
    dup=num
    while num>0:
        rem=num%10
        sum=sum+Factorial(rem)
        num//=10
    if dup==sum:
        return f'{dup} is a Strong Number'
    return f'{dup} is not a Strong Number'
num=int(input("Enter the Number:-"))
print(Strong(num))
        
