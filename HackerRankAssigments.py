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

#Assigment 3
n = int(input())
for i in range(1,n+1):
    print(i,end="")

#Assigment 4
    n = int(input())
    student_marks = {}
    for _ in range(n):
        name, *line = input().split()
        scores = list(map(float, line))
        student_marks[name] = scores
    query_name = input()
    avarage=sum(student_marks)/len(query_name)
    print(f"{avarage}")

    