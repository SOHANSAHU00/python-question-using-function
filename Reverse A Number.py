#WAF TO REVERSE A NUMBER.
def Rev(num,total=0):
    dup=num
    while num>0:
        rem=num%10
        total=10*total+rem
        num//=10
    return f'{dup} Reverse of this number is:-{total}'
print(Rev(1234))
print(Rev(4567))
