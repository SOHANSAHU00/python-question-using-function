#WAF TO CHECK GIVEN NUMBER IS PALINDROME OR NOT.
def PalinDrome(num,total=0):
    dup=num
    while num>0:
        rem=num%10
        total=10*total+rem
        num//=10
    if dup==total:
        return f'{dup} is a PalinDrome Number'
    return f'{dup} is Not a PalinDrome Number'
print(PalinDrome(121))
