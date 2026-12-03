def divisible5(n):
    if(n%5 ==0):
        return True
    return False

a = [1, 34, 565, 355, 67543, 455, 443226, 33455]

f = list (filter(divisible5, a))
print(f)
