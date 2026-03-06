#WAF TO CHECK NUMBER IS DISARUM NUMBER OR NOT.
def Disarum(num,total=0):
    power=len(str(num))
    dup=num
    while num>0:
        rem=num%10
        total=total+rem**power
        power-=1+
        num//=10
    if dup==total:
        return f'{dup} is a disarum number'
    return f'{dup} is not a disarum number'
print(Disarum(135))
