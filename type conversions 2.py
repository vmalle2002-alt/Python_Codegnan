'''# reading dict from user
n = int(input())
d= {}
for i in range(0,n,1):
    key,value = map(int,input().split())
    d[key] = value
    print(d)'''

#sec to hrs conversion
sec = 10000
h = 10000//3600
min_sec = sec_h*3600
min = in_sec//60
S= min_sec-min*60
print(h,min,S)



