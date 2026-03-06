#WAF TO REVERSE A NUMBER(USING PLACE).
def Rev(num,total=0):
    dup=num
    power=10**(len(str(num))-1)
    while num>0:
        rem=num%10
        total=total+rem*power
        power//=10
        num//=10
    return f'{dup} Reverse of this number is-{total}'
print(Rev(456))
    
