for i in range(1, 6):
    print(str(i) * i)

#"*" → star triangle

#str(i) → number triangle

#"A" → letter triangle

for i in range(1,6):
    print("*" * i)


for i in range(5, 0, -1):
    print("*" * i)

    
for i in range(1, 6):
    print(" " * (5-i) + str(i) * i)


for i in range(1, 6):
    for j in range(1, i+1):
        print(j, end="")
    print()


for i in range(5, 0, -1):
    for j in range(1, i - 1):
        print(j, end="")
        
    print()