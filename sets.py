Python 3.14.5 (tags/v3.14.5:5607950, May 10 2026, 10:43:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#sets
a=[4,6.7,5+9j,'pooja',True,False]
a=[4,6.7,5+9j,'pooja',True,False}
SyntaxError: closing parenthesis '}' does not match opening parenthesis '['
a={4,6.7,5+9j,'pooja',True,False}
print(a)
{False, True, 'pooja', (5+9j), 4, 6.7}
type(a)
<class 'set'>

#add()
a={4,5,6,7,8,9,10}
a.add(20)
a
{4, 5, 6, 7, 8, 9, 10, 20}
b={4,5,6}
a.issuperset(b)
True
b.issubset(a)
True
a.issubset(b)
False
b.issuperset(a)
False

#union
a={1,2,3,4,5,9}
b=4,5,6,7,8,0}
SyntaxError: unmatched '}'
{b=4,5,6,7,8,0}
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
b={4,5,6,7,8,0}
a.union(b)
{0, 1, 2, 3, 4, 5, 6, 7, 8, 9}
a
{1, 2, 3, 4, 5, 9}
b
{0, 4, 5, 6, 7, 8}
a.union(b)
{0, 1, 2, 3, 4, 5, 6, 7, 8, 9}
b.intersection(a)
{4, 5}
a.intersection(b)
{4, 5}
a
{1, 2, 3, 4, 5, 9}
b
{0, 4, 5, 6, 7, 8}
b.union(a)
{0, 1, 2, 3, 4, 5, 6, 7, 8, 9}

a={1,2,3,4,5,6,7}
b={4,5,6,7,8,9}
a.update(b)
a
{1, 2, 3, 4, 5, 6, 7, 8, 9}
b
{4, 5, 6, 7, 8, 9}
b.update(a)
b
{1, 2, 3, 4, 5, 6, 7, 8, 9}

a={10,20,30,40,50,60}
b={40,50,60,70,80,90}
a.difference(b)
{10, 20, 30}
b.difference(a)
{80, 90, 70}
a
{50, 20, 40, 10, 60, 30}
b
{80, 50, 70, 40, 90, 60}
a.symmetric_difference(b)
{70, 10, 80, 20, 90, 30}
b.symmetric_difference(a)
{70, 10, 80, 20, 90, 30}
a
{50, 20, 40, 10, 60, 30}
b
{80, 50, 70, 40, 90, 60}

a.difference_update(b)
a
{20, 10, 30}
b.difference_update(a)
b
{80, 50, 70, 40, 90, 60}
a={11,12,13,14,15,16}
b={12,13,14,15,16,17}
a.intersection_update(b)
a
{12, 13, 14, 15, 16}
b.intersection_update(a)
b
{12, 13, 14, 15, 16}
a
{12, 13, 14, 15, 16}
b
{12, 13, 14, 15, 16}

a={5,6,7,,8,9,10}
SyntaxError: invalid syntax
a={5,6,7,8,9,10}
b={1,3,2,4,5,6}
a.symmetric_difference_update(b)
a
{1, 2, 3, 4, 7, 8, 9, 10}
>>> b.symmetric_difference_update(a)
>>> b
{5, 6, 7, 8, 9, 10}
>>> a.pop()
1
>>> a.copy()
{2, 3, 4, 7, 8, 9, 10}
>>> a.clear()
>>> a.remove(9)
Traceback (most recent call last):
  File "<pyshell#74>", line 1, in <module>
    a.remove(9)
KeyError: 9
>>> b.remove(1)
Traceback (most recent call last):
  File "<pyshell#75>", line 1, in <module>
    b.remove(1)
KeyError: 1
>>> a
set()
>>> b
{5, 6, 7, 8, 9, 10}
>>> b.remove(5)
>>> b
{6, 7, 8, 9, 10}
>>> 
>>> a={3,4,5,6,7,8}
>>> a.discard(8)
>>> a
{3, 4, 5, 6, 7}
>>> a={1,2,3,4,5}
>>> b={6,7,8,9,10}
>>> a.isdisjoint(b)
True
>>> b.isdisjoint(a)
True
>>> len(a)
5
>>> a.count(1)
Traceback (most recent call last):
  File "<pyshell#89>", line 1, in <module>
    a.count(1)
AttributeError: 'set' object has no attribute 'count'
>>> a.index(1)
Traceback (most recent call last):
  File "<pyshell#90>", line 1, in <module>
    a.index(1)
AttributeError: 'set' object has no attribute 'index'
