'''###check whether the numbers are even or odd number
num1=55
num2=66
num3=78
if num1%2==0:
    print(f'{num1} is even')
else:
    print(f'{num1} is odd')
if num2%2==0:
    print(f'{num2} is even')
else:
    print(f'{num2}is  odd')
if num3%2==0:
    print(f'{num3} is even')
else:
     print(f'{num3} is odd')'''
'''# range function:
for num in range (1,11):
    print(num,end=' ')
else:
    print('Program done')'''
    
'''for num in range(1,11):
    print(num)'''

'''for num in range(1,11):
    print(num,end=" ")
else:
    print("Program done")
    print("Hello")'''

'''# even numbers between 1-100
for i in range(1,100):
    if i%2==0 and i>0:
        print(i,end=" ")'''
           
'''# odd numbers between 1-100
for i in range(0,101,2):
    if i%2!=0 and i>0:
        print(i,end=" ")'''

'''# tables
n=int(input())
for i in range(1,11):
    print(f"{n} * {i} ={n*i}")'''

'''lst = [2,5,6,7,8,9]
res = []
for i in range(len(lst)):
               if lst[i] % 2 == 0:
                 res.append(lst[i])

print(res)'''


lst = [2,5,6,7,8,9]
res = []
for i in range(len(lst)):
    num = lst[i]
    if lst[i] % 2 == 0:
     res.append(lst[i])
print(res)               
    
    

