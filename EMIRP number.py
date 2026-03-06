#write a function to check number is emirp or not.

def Prime(num):
    if num>0:
        for val in range(2,int(num**0.5)+1):
            if num%val==0:
                return False
        return True
    return False
def Palindrome(num,sum=0):
    dup=num
    while num>0:
        rem=num%10
        sum=10*sum+rem
        num//=10
    return sum
def Emirp(num):
    rev=Palindrome(num)
    if Prime(num) and num!=rev and Prime(rev):
        return f'{num} is a EMIRP Number'
    return f'{num} is not  a EMIRP Number'
num=int(input("Enter The Number:-"))
print(Emirp(num))
l
