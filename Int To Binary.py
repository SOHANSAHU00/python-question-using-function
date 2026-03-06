#WAF TO CONVERT INT TO BINARY NUMBER.

def Bin(num,total=0, place=1):
   
    dup=num
    while num>0:
        rem=num%2
        total=total+rem*place
        place*=10
        num//=2
    return f'{dup} convert into Binary:-{total}'
print(Bin(10))
