def print_mine(some_string):
    print('my',some_string)

print_mine('laptop')

def square(x):
    return x*x

side=5
area=square(side)
print(f'area of square with side {side} = {area}')

def say_hi():
    print('Hi')

say_hi()

def print_whose(some_string,owner='mine'):
    print(f'{some_string} is {owner}.')

print_whose('laptop','his')
print_whose('laptop')

import os

def print_decomposition(fname):
    print('filename:',fname)
    print('dirname:',os.path.dirname(fname))
    print('basename:',os.path.basename(fname))

fname_email_es='emails/esleeisgo.txt'
print_decomposition(fname_email_es)

dname_current=os.getcwd()
print_decomposition(dname_current)

import os

dname_cwd=os.getcwd()
dname='emails'
fname_email=os.listdir(dname)
print(fname_email)
for fname in fname_email:
    fname_joined=os.path.join(dname_cwd,dname,fname)
    print(fname_joined)
    print(os.path.splitext(fname_joined))

print(os.path.exists('emails'))
print(os.path.exists('emails/es.txt'))
print(os.path.exists('emails/esleeisgo.txt'))