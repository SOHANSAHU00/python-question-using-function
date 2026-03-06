#write a function to check number is fasiniating or not.
def Fasiniating(num):
    result=str(num*1)+str(num*2)+str(num*3)
    for val in range(1,10):
        if str(val) not in result:
            return f'{num} is not a fasiniating number'
    return f'{num} is a fasiniating number'
print(Fasiniating(192))
