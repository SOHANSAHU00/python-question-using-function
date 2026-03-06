#WAF TO CONVERT BINARY TO INT NUMBER.
def Intgr(num,total=0,power=0):
    dup=num
    while num>0:
        rem=num%10
        total=total+rem*(2**power)
        power+=1
        num//=10
    return f'{dup} Covert into Integer:-{total}'
print(Intgr(1101))
    
    
