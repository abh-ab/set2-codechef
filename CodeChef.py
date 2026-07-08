#Reverse the number
t = int(input())

for _ in range(t):
    n = input()
    print(int(n[::-1]))
    
    
#Simple Sorting 
n = int(input())

arr = []

for _ in range(n):
    arr.append(int(input()))

arr.sort()

for num in arr:
    print(num)
    
    
#Lapindromes
t = int(input())

for _ in range(t):
    s = input().strip()
    n = len(s)

    if n % 2 == 0:
        left = s[:n // 2]
        right = s[n // 2:]
    else:
        left = s[:n // 2]
        right = s[n // 2 + 1:]

    if sorted(left) == sorted(right):
        print("YES")
    else:
        print("NO")


