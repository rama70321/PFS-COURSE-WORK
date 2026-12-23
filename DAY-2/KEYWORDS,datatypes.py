Python 3.11.4 (tags/v3.11.4:d2340ef, Jun  7 2023, 05:45:37) [MSC v.1934 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
import keyword
print(keyword.kwlist)
['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield']
print(len(keyword.kwlist))
35
a=10
b=345
c=300.34
d=566.85
6=34+45j
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
g=34+45j
type(a)
<class 'int'>
type(b)
<class 'int'>
>>> type(c)
<class 'float'>
>>> KeyboardInterrupt
>>> type(d)
<class 'float'>
>>> type(g)
<class 'complex'>
>>> a="rama"
>>> b=[1,2,3,4]
>>> c=(2,4,6,8)
>>> type(a)
<class 'str'>
>>> type(b)
<class 'list'>
>>> type(c)
<class 'tuple'>
>>> d=(a,2,d)
>>> type(d)
<class 'tuple'>
>>> d
('rama', 2, 566.85)
>>> a
'rama'
>>> s={1,2,3,4}
>>> type(s)
<class 'set'>
>>> f={1:name,2:age,3:roll no}
SyntaxError: invalid syntax. Perhaps you forgot a comma?
>>> f={1:name,2:age,3:roll no}
SyntaxError: invalid syntax. Perhaps you forgot a comma?
>>> f={1:name,2:age,3:no}
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    f={1:name,2:age,3:no}
NameError: name 'name' is not defined
>>> f={1:name,2:age,3:roll no}
SyntaxError: invalid syntax. Perhaps you forgot a comma?
>>> f={1:name,2:age,3:roll no}
... SyntaxError: invalid syntax. Perhaps you forgot a comma?
KeyboardInterrupt
>>> f={1:name,2:age,3:roll no}
... SyntaxError: invalid syntax. Perhaps you forgot a comma?
SyntaxError: invalid syntax. Perhaps you forgot a comma?
>>> f={1:"name",2:"age",3:"roll no"}
>>> type(f)
<class 'dict'>
