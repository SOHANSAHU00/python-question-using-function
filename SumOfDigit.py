#WAF TO ADD ALL DIGIT OF A GIVEN NUMBER.
def AddDigit(num,sum=0):
    while num>0:
        rem=num%10
        sum=sum+rem
        num//=10
    return sum
print(AddDigit(123))
print(AddDigit(125))
