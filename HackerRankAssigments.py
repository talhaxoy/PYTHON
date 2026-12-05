#Assigment 1 
a = int(input())
b = int(input())

print(a + b)
print(a - b)
print(a * b)

#Assigment 2
n = int(input())arr = map(int, input().split())
    
unique_score = list(set(arr))
unique_score.sort()
print(unique_score[-2])
    