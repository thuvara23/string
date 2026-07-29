Python 3.13.0 (tags/v3.13.0:60403a5, Oct  7 2024, 09:38:07) [MSC v.1941 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#string handling management
#string operations
#indexing
name='thuvara'
name[0]
't'
name[-1]
'a'
#slicing
name[:3]
'thu'
name[::-1]
'aravuht'
#ranging
name[2:5]
'uva'
#To find string funcation and method
name='indra'
age=45
print(f'my mom name is {name} her age is {age}')
my mom name is indra her age is 45
print('my mom name is',name,'her age is' age)
SyntaxError: invalid syntax. Perhaps you forgot a comma?
print('my mom name is',name,'her age is' ,age)
my mom name is indra her age is 45
#string supporting function
'thuvar'.capitalize()
'Thuvar'
'thuvar'.casefold()
'thuvar'
'thuvar'.center()
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    'thuvar'.center()
TypeError: center expected at least 1 argument, got 0
'thuvar'.center(50)
'                      thuvar                      '
'thuvara'.ljust(60)
'thuvara                                                     '
'thuvara'.rjust(60)
'                                                     thuvara'
'thuvara'.upper()
'THUVARA'
'thuvara'.lower()
'thuvara'
'thuvara'.find('2')
-1
'thuvara'.find('u')
2
'thuvara'.index(2)
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    'thuvara'.index(2)
TypeError: index() argument 1 must be str, not int
'thuvara'.index('2')
Traceback (most recent call last):
  File "<pyshell#29>", line 1, in <module>
    'thuvara'.index('2')
ValueError: substring not found
'thuvara'.index('1')
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    'thuvara'.index('1')
ValueError: substring not found
'thuvara'.index('1')
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    'thuvara'.index('1')
ValueError: substring not found
'thuvara'.index('t')
0
'282'.zfill(10)
'0000000282'
'282'.center(10)
'   282    '
'282'.rjust(5)
'  282'
'282'.rjust(50)
'                                               282'
'282'.ljust(50)
'282                                               '
'282'.rjust(50,'*')
'***********************************************282'
'282'.ljust(50,'*')
'282***********************************************'
'282'.center(50,'*')
'***********************282************************'
'thuvara'.split()
['thuvara']
'thuvara'.lstrip()
'thuvara'
'          thuvara       '.split()
['thuvara']
'          thuvara       '.lsplit()
Traceback (most recent call last):
  File "<pyshell#44>", line 1, in <module>
    '          thuvara       '.lsplit()
AttributeError: 'str' object has no attribute 'lsplit'. Did you mean: 'rsplit'?
'          thuvara       '.lstrip
<built-in method lstrip of str object at 0x000002164F89A330>
'          thuvara       '.lstrip()
'thuvara       '
'          thuvara       '.rstrip()
'          thuvara'
'thuvara'.count(a)
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    'thuvara'.count(a)
NameError: name 'a' is not defined
'thuvara'.count('a')
2
'thuvara'.startswith('t')
True
'thuvara'.endswith('a')
True
'/'.join('25','may','2026')
Traceback (most recent call last):
  File "<pyshell#52>", line 1, in <module>
    '/'.join('25','may','2026')
TypeError: str.join() takes exactly one argument (3 given)
>>> '/'.join(['25','may','2026'])
'25/may/2026'
>>> 'thuvara',' ','kesh'.partition(' ')
('thuvara', ' ', ('kesh', '', ''))
>>> 'thuvara kesh'.partition(' ')
('thuvara', ' ', 'kesh')
>>> 'thuvara kesh'.removeprefix('h ')
'thuvara kesh'
>>> 'thuvara kesh'.removeprefix('t')
'huvara kesh'
>>> 'thuvara kesh'.removesuffix('h')
'thuvara kes'
>>> '
SyntaxError: unterminated string literal (detected at line 1)
>>> 
>>> 'thuvara kesh'.isalnum()
False
>>> 'thuvara kesh'.isalpha()
False
>>> 'thuvara kesh'.isdecimal()
False
>>> 'thuvara kesh'.isascii()
True
>>> 'thuvara kesh'.isidentifier()
False
>>> 'thuvarakesh'.isidentifier()
True
>>> 'thuvarakesh'.islower()
True
>>> 'thuvarakesh'.isspace()
False
