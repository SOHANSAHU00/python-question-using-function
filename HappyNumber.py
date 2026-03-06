#write a function to check number is happy or not.
def Sqr(num):
    sum=0
    while num>0:
        rem=num%10
        sum=sum+rem**2
        num//=10
    return sum
def Happy(num):
    dup=num
    while num>9:
        num=Sqr(num)
    if num==1 or num==7:
        return f'{dup} is a happy number'
    return f'{dup} is not a happy number'
print(Happy(13))
