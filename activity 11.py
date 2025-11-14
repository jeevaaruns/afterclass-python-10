n=int(input('enter the no,. of rows : '))
for i in range(n):
    for j in range(i+1):
        print('*',end=' ')
    print()
print('square pattern')
for i in range(4):
    for j in range(5):
        print("*",end=" ")
    print()
print('inverted triangle pattern')
for i in range(4,0,-1):
    for j in range(i):
        print('*',end=' ')
    print()

print('floyds triangle')
row=int(input('enter the no. of rows: '))
number=1
for i in range(1,row +1):
    for j in range(i+1):
        print(number,end=" ")
        number=number + 1
    print()

print('pyramid')
n=4
for i in range(n):
    #spaces
    for j in range(n-i-1):
        print(' ',end=" ")
    for k in range(2*i+1):
        print("*",end=' ')
    print()
for i in range(n-2,-1,-1):
    #spaces
    for j in range(n-i-1):
        print(' ',end=" ")
    for k in range(2*i+1):
        print("*",end=' ')
    print()
