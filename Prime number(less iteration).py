#WAF TO CHECK NUMBER IS A PRIME NUMBER OR NOT.(IN EFFICIENT WAY)
def Prime(num):
    if num>1:
        for val in range(2,int(num**0.5)+1):
            if num%val==0:
                return f'{num} is not a Prime Number'
            return f'{num} is a Prime Number'
    return f'{num} is not a Prime Number'
print(Prime(0))
