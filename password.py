atempts = 3

name = input('Name is: ')
password = input('Password is ')

while atempts < 0:
    if name != 'Alex' and password != '123':
        print('Incorect Name or Password')
        name = input('Name is: ')
        password = input('Password is ')
    
        atempts -= 1


print(f'Hello {name}, You are loged in')
