'''nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]

def binary_palindrome(n):
    binary = ""
    while n > 0:
        binary = str(n % 2) + binary
        n //= 2
    return binary

def is_palindrome(s):
    return s == s[::-1]

result = []

for num in nums:
    binary = binary_palindrome(num)
    if is_palindrome(binary):
        result.append(num)

print(result)
'''
'''
l = [1, 2, 3, 4, [4, 5, 6]]
r =[]
for x in l:
    if isinstance(x, list): 
        for y in x:
            r.append(y)      
    else:
        r.append(x)         

print(r)'''


