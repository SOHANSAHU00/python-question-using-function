#write a function to check number is a palyprime or not.

def Prime(num):
    if num>0:
        for val in range(2,int(num**0.5)+1):
            if num%val==0:
                return False
        return True
def Palindrome(num,rev=0):
    dup=num
    while num>0:
        rem=num%10
        rev=10*rev+rem
        num//=10
    if dup==rev:
        return True
    return False
def PalyPrime(num):
    if Prime(num) and Palindrome(num):
        return f'{num} is a PalyPrime Number'
    return f'{num} is Not  a PalyPrime Number'
num=int(input("Enter the Number:-"))

print(PalyPrime(num))
