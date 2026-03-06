#WAF TO CHECK NUMBER IS A PRIME NUMBER OR NOT.
def Prime(num,count=0):
    for val in range(1,num+1):
        if num %val==0:
            count+=1
    if count==2:
        return f'{num} is a prime Number'
    return f'{num} is Not a prime Number'
print(Prime(17))
