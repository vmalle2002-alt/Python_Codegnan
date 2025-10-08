'''# example
d = {1:"A", "A":1,"Hi":"Hello",(1,2,3):(10,20,30), 12.241:10.00}
print(d)'''

'''# example
# duplicate keys
d = {1:"A", "A":1, "Hi":"Hello",(1,2,3):(10,20,30), 12.241:10.00, 1:'z'}
print(d)'''


'''# values access by using passing keys
d = {1:"A", "A":1, "Hi":"Hello",(1,2,3):(10,20,30), 12.241:10.00,1:'z'}
print(d[1])
print(d["A"])
# values update and items
d[1] ="X"
print(d[1])
d['1'] = 'X'
print(d['1'])
print(d)'''

'''# empty dictionary representation
d1 = {}
d2 = dict()
print(type(d1),type(d2))'''


#### Methods:
'''d = {1:"A", "A":1, "Hi":"Hello",(1,2,3):(10,20,30), 12.241:10.00,1:'z'}
print(d.get(1))
print(d.get(10))
print(d.get(10, 'Key not present'))
print(d.get(10,0))'''

'''d1 = {"batch":39, "Course":"PFS"}
d2 = {"Course":"JFS", "lang":"java"}
d1.update(d2)
print(d1)'''

'''##popitem(),pop(key), clear()
d= {'batch': 39, 'Course': 'PFS', 'lang' : 'Python'}
print(d.popitem())
print(d.pop('Course'))
print(d)
d.clear()
print(d)'''

'''d= {'batch': 39, 'Course': 'PFS', 'lang' : 'Python'}
print(d.keys())
print(d.values())
print(d.items())'''

'''d= {'batch': 39, 'Course': 'PFS', 'lang' : 'Python'}
print(list(d.keys())[0])'''


'''t = (10,20,[1,2,3,4], 30)
t[2].append(100)
print(t)'''
