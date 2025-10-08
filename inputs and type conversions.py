'''# string to integer,float,boolean,list,tuple,and set operations
string = input()
print("Integer conv :", int(string))
print("Float conv :", float(string))
print("Boolean conv :", bool(string))
print("List conv :", list(string))
print("Tuple conv :", tuple(string))
print("Set conv :", set(string))'''

'''# List to string, tuple,ste conversions
list_nums = list(map(int, input().split()))
print(list_nums)
string_list = str(list_nums)
print(string_list)
print(string_list[:3])
print("tuple conv:", tuple(list_nums))
print("Set conv:", set(list_nums))'''

'''# list to dictionary conversion
lst = [['a',1],['b',2],['c',3]]
print(dict(lst))'''


'''# Tuple to list, string, set conversions
t = tuple(map(int, input().split()))
print("String conv:", str(t)[:5])
print("List conv:", list(t))
print("Set conv:", set(t))'''

# set to list, string, tuple conversions
s = set(map(int, input().split()))
print(s)
print("Stringconv:", str(s)[:5])
print("List conv:",lst(s))
print("Tuple conv:", tuple(s))
