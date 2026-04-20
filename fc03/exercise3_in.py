print('hello world')

name='Eunsang'
print(name)

print('My name is', name, '.')
print('My name is ' + name + '.')
print('My name is %s.' % name)
print(f'My name is {name}.')

first_name='Eunsang'
last_name='Lee'
profession='student'
affiliation='Yonsei University'
print('Hello, %s %s. You are a %s at %s.' % (first_name, last_name, profession, affiliation))
print(f'Hello, {first_name} {last_name}. You are a {profession} at {affiliation}.')

print('This program adds two numbers')
operand1=int(input('number 1: '))
operand2=int(input('number 2: '))
print(f'{operand1} + {operand2} = {operand1 + operand2}')

print('This program calculates the area of a circle')
operand1=input('number 1: ')
print(operand1)
print(type(operand1))
operand2=input('number 2:')
print(f'{operand1} + {operand2} = {operand1 + operand2}')
