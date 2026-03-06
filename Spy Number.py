#write a function to check number is spy or not.
def Spy(num):
    dup=num
    sum=0
    mul=1
    while num>0:
        rem=num%10
        sum=sum+rem
        mul=mul*rem
        num//=10
    if sum==mul:
        return f'{dup} is a spy number'
    return f'{dup} is a spy number'
print(Spy(123))
