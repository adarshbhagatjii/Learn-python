
# Nested if :--- it means that if inside a if condition 
# if first condition get satisfied then it will go to the nested part otherewise it wi will not check the nested part condition. 


# example:---------- 

# age= int(input('enter the age: '))
# gender= input('enter yue gender: ')

# if age>=18:
#     if gender.lower()=='male':
#         print('hello mr u are elligible')
#     elif gender.lower()=='female':
#         print('hello miss u are elligible')
#     else:
#         print('hello you are also elligble')
# else:
#     print('hello you are not elligble')

 

#q1. 

# num =int(input('Enter the number: '))
# if num%2==0:
#     if num>5 :
#         print('valid number')
#     else:
#         print(' number is <5')
# else:
#     print('odd no')    


#Q2 

# num =int(input('Enter the number: '))
# if num%2==1:
#     if num%5==0 :
#          if num%7==0 :
#             print('valid number')
#          else:
#             print(' number is not divisble by 7')  
#     else:
#             print(' number is not divisble by 5')      
# else:
#     print('even no ')


#q3 

# username =input('Enter your username: ')
# password =input('Enter your username: ')


# if username == 'python':
#     if password == 'python master' :
#         print('valid paseord')
#     else:
#         print('invalid username')    
# else:
#     print('invalid username')

#Q4. 

# ls =eval(input('Enter the list: '))

# if len(ls)%2!=0:
#     mid =ls[len(ls)//2]
#     if mid % 2==0:
#         print('even no') 
#     else:
#         print('odd no')
# else:
#     print('no middle element')

#Q5. 
# val =eval(input('Enter the val: '))

# if type(val)== tuple:
#     if len(val)%2!=0:
#         if type(val[len(val)//2])==str:
#             if val[len(val)//2]== val[len(val)//2][::-1]:
#                 if len( val[len(val)//2])>8:
#                     print('all condition satisfied')
#                 else:
#                     print('len>8')
#             else:
#                 print('not a pallindrome')
#         else:
#             print('not a string type')
#     else:
#         print('no middle value')
# else:
#     print('not a tuple')

#6. 
# val =eval(input('Enter the val: '))

# if type(val)== tuple:
#     if len(val)%2!=0:
#         mid=val[len(val)//2]
#         if type(mid)==str:
#             if mid[0].lower() in 'aeiou':
#                 if len(mid)>8:
#                     print('all condition satisfied')
#                 else:
#                     print('len<8')
#             else:
#                 print('not start with vowel')
#         else:
#             print('not a string type')
#     else:
#         print('no middle value')
# else:
#     print('not a tuple')


