Python 3.11.4 (tags/v3.11.4:d2340ef, Jun  7 2023, 05:45:37) [MSC v.1934 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#sets{}

a={4,6.7,"rakshith",5+9j,True,False}
print(a)
{False, True, (5+9j), 4, 6.7, 'rakshith'}
type(a)
<class 'set'>

#add()
a={4,5,6,7,8,9,10}
a.add(20)
a
{4, 5, 6, 7, 8, 9, 10, 20}

#issubset()
a={2,3,4,5,6,7,8,9,10}
b={5,6,7,8,9}
a.issubset(b)
False
b.issubset(a)
True

#issuperset()
a={3,4,5,6,7,8,9,10}
b={3,4,5,6,7}
a.issuperset(b)
True
b.issuperset(a)
False

a={6,9,1,5,6,10,11,12}
print(a)
{1, 5, 6, 9, 10, 11, 12}

#union()

a={4,5,6,7,8,9,}
b={1,2,3,4,5,6}
a.union(b)
{1, 2, 3, 4, 5, 6, 7, 8, 9}
a
{4, 5, 6, 7, 8, 9}

#intersection()

a={6,7,8,9,10,11,12}
b={10,11,12,13,14,15}
a.intersection(b)
{10, 11, 12}
b.intersection(a)
{10, 11, 12}

#update()
a={2,3,4,5,6,7,8}
b={6,7,8,9,10,11}
a.update(b)
a
{2, 3, 4, 5, 6, 7, 8, 9, 10, 11}
a
{2, 3, 4, 5, 6, 7, 8, 9, 10, 11}
b
{6, 7, 8, 9, 10, 11}
b.update(a)
b
{2, 3, 4, 5, 6, 7, 8, 9, 10, 11}
b
{2, 3, 4, 5, 6, 7, 8, 9, 10, 11}

#difference()
a={10,20,30,40,50,60}
b={40,50,60,70,80,90}
a.difference(b)
{10, 20, 30}
>>> b.difference(a)
{80, 90, 70}
>>> 
>>> #symmetric_difference()
>>> 
>>> a={2,3,4,5,6,7,8,9,10,}
>>> b={4,5,6,7,8,9,10,11,12}
>>> a.symmetric_difference(b)
{2, 3, 11, 12}
>>> b.symmetric_difference(a)
{2, 3, 11, 12}
>>> 
>>> #difference_update()
>>> a={1,2,3,4,5,6,7,8}
>>> b={4,5,6,7,8,9,10}
>>> a.difference_update(b)
>>> a
{1, 2, 3}
>>> b.difference_update(a)
>>> b
{4, 5, 6, 7, 8, 9, 10}
>>> 
>>> #intersection_update()
>>> 
>>> a={11,12,13,14,15,16}
b={12,13,14,15,16,17}
a
{16, 11, 12, 13, 14, 15}
a.intersection_update(b)
a
{12, 13, 14, 15, 16}
b.intersection_update(a)
b
{12, 13, 14, 15, 16}

#symmetric_difference_update()

a={5,6,7,8,9,10}
b={1,2,3,4,5,6}
a.symmetric_difference_update(b)
a
{1, 2, 3, 4, 7, 8, 9, 10}
b.symmetric_difference_update(a)
b
{5, 6, 7, 8, 9, 10}

#copy()

a={2,3,4,5,6}
a.copy()
{2, 3, 4, 5, 6}

#clear()
a={2,4,52,1,51}
a.clear()
a
set()

#pop()

a={5,6,7,8,9,10}
a.pop(9)
Traceback (most recent call last):
  File "<pyshell#104>", line 1, in <module>
    a.pop(9)
TypeError: set.pop() takes no arguments (1 given)
a={4,5,6,7,8,9,10}
a.pop(9)
Traceback (most recent call last):
  File "<pyshell#106>", line 1, in <module>
    a.pop(9)
TypeError: set.pop() takes no arguments (1 given)
a.pop()
4

#remove()

a={1,2,3,4,5,6,7,8}
a.remove(8)
a
{1, 2, 3, 4, 5, 6, 7}

#discard()

a={3,4,5,6,7,8}
a.discard(3)
a
{4, 5, 6, 7, 8}

#isdisjoint()

a={1,2,3,4,5}
b={6,7,8,9,10}
a.isdisjoint(b)
True
a={4,5,6,7,8}
b={7,8,9,10,11}
b.isdisjoint(a)
False

#len()

a={3,4,5,6,7,8,9,10}
len(a)
8
a.index(6)
Traceback (most recent call last):
  File "<pyshell#134>", line 1, in <module>
    a.index(6)
AttributeError: 'set' object has no attribute 'index'
a.count(3)
Traceback (most recent call last):
  File "<pyshell#135>", line 1, in <module>
    a.count(3)
AttributeError: 'set' object has no attribute 'count'
#task

a=[9,1,5,2,8,4,6,3,7,0]
#op:[7,6,4,3,0,9,8,5,2,1]
a1=a[0:5]
a1
[9, 1, 5, 2, 8]
a2=[5:10]
SyntaxError: invalid syntax
a2=a[5:10]
a2
[4, 6, 3, 7, 0]
a1.sort()
a1
[1, 2, 5, 8, 9]
a2.sort()
a2
[0, 3, 4, 6, 7]
a1.reverse()
a1
[9, 8, 5, 2, 1]
a2.reverse()
a2
[7, 6, 4, 3, 0]
a=a2+a1
a
[7, 6, 4, 3, 0, 9, 8, 5, 2, 1]
