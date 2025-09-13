# if - elif - else  :- if first if consition is not satisfied then it will go for the next elif condition 
# if first consition is got satisfied then it will directly exit it will not check the elif conditon

# Example :--------

# age = int(input('enter the age : '))

# if age <18 :
#     print('not Eligible')
# elif age>18 and age<=30:
#     print('elligible to vote')
# elif age>30 and age<=60:
#     print('ypu are also elligible to vote')
# elif age>60:
#     print('take rest no need to vote')
# else:
#     print('All consition are not satisfied')





 #Q1 

# char=input('Enter the character: ')

# if 'A' <= char <='Z' :
#     print(chr(ord(char)+32))
# elif 'a' <= char <= 'z':
#     print(chr(ord(char)-32))
# elif '0' <= char <= '9':
#     print('digit')
# else:
#     print('Special case ')


# 2. 

# data=eval(input('Enter the character: '))

# if type(data) == int :
#     print('interger')
# elif type(data) == float :
#     print('float')
# elif type(data) == str :
#     print('string')
# elif type(data) == bool :
#     print('bool')
# elif type(data) == list :
#     print('List')
# elif type(data) == tuple :
#     print('tuple')
# elif type(data) == set :
#     print('set')
# elif type(data) == dict :
#     print('dict')
# else:
#     print('Out of datatype')

# 3. 

# data=eval(input('Enter the data: '))

# if type(data)== str:
#     print(f'length of str is : {len(data)}')
# elif type(data) == list :
#     print(f'poped element is : {data.pop()}')
# elif type(data) == tuple :
#     print(f'reversed tuple  is : {data[::-1]}')
# else :
#     print('invalid input')


#4. 

# digit = input('enter the digit : ')

# if len(digit) ==1:
#     print('Single digit')
# elif len(digit) ==2:
#     print('double digit')
# elif len(digit) ==3:
#     print('triple digit')
# else:
#     print('Invalid ')


# 5. 

# data=eval(input('Enter the character: '))

# if type(data) == int :
#     print('interger data type')
# elif type(data) == float :
#     print('float data type')
# elif type(data) == bool :
#     print('bool data type')
# elif type(data) == complex :
#     print('complex data type')
# else:
#     print('Out of Individual datatype')



#6. 


# age = int(input('enter the age : '))

# if 0 <= age <=17 :
#     print('child')
# elif 18 <= age <=30:
#     print('adult')
# elif 31 <= age <=60:
#     print('Men')
# elif 61  <= age <=100:
#     print('Senior citizen')
# else:
#     print('Invalid')

#7. 

# exp = int(input('enter the experience : '))

# if 0 <= exp <=2 :
#     print('No hike')
# elif 3 <= exp <=5:
#     print('5000 hike')
# elif 6 <= exp <=8:
#     print('7000 hike')
# elif exp>=9:
#     print('10000 hike')
# else:
#     print('Invalid')

# 8. 

# a,b,c=65,34,76

# if a<b and a<c:
#     print('A is smallest ')
# elif b<a and b<c:
#     print('B is smallest ')
# else:
#     print('C is smallest ')



#9.  


# sub1, sub2, sub3, sub4, sub5 =int(input('enter the marks of sub1: ')), int(input('enter the marks of sub2: ')), int(input('enter the marks of sub3: ')), int(input('enter the marks of sub4: ')), int(input('enter the marks of sub5: '))
# avg= (sub1+ sub2 + sub3 + sub4 + sub5) // 5

# if 90 <= avg <= 100:
#     print('distinction')
# elif 75 <= avg <= 89:
#     print('first Class')
# elif 60 <= avg <= 74:
#     print('Second Class')
# elif 50 <= avg <= 59:
#     print('Third Class')
# elif  avg < 50:
#     print('fail ')
# else:
#     print('invalid')

#10.  


# data=input('Enter the character: ')

# if data.isupper() :
#     print('Uppercase')
# elif data.islower():
#     print('Lower')
# elif data.isdigit() :
#     print('digit')
# else :
#     print('special character')

#11. 

# data=input('Enter the string: ')

# if 'a'<= data[-1] <= 'z' or  'A'<= data[-1] <= 'Z' or '0'<= data[-1] <= '9':
#     print('not a special character')
# else:
#     print('special character') 