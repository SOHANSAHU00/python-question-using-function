#WAF TO CHECK NUMBER IS AMSTRONG NUMBER OR NOT.
def Amstrong(num,total=0):
    power=len(str(num))
    dup=num
    while num>0:
        rem=num%10
        total=total+rem**power
        num//=10
    if dup==total:
        return f'{dup} is a Amstrong number'
    return f'{dup} is Not a Amstrong number'
print(Amstrong(370))
