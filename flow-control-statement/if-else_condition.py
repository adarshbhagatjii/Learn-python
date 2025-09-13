# if - else condition  


# age=int(input("Enter your age : "))

# if age>=18 :
#     print('Eligible to vote')
# else:
#     print('Not elligible to vote')

# strr= input("enter the string")

# if strr[-1].lower() not in 'aeiou':
#     print('consonant')
# else:
#     print('vowel')



#q1.

# chrr= input("enter the character")

# if 'A'<= chrr <='Z':
#     print(chr(ord(chrr)+32))
# else:
#     print(chr(ord(chrr)-32))


#Q2. 
# num=input('enter the number')

# if num>0:
#     print('positive no')
# else:
#     print('negative no ')

#3

# strr=input("enter the string ")


# if strr == strr[::-1]:
#     print(f'The given string :{strr} is pallindrome')
# else:
#     print(f'The given string :{strr} is not pallindrome')

#4. 

# num1, num2=int(input('Enter num1')), int(input('Enter num2'))

# if num1>num2 :
#      print(f"{num1} is greater")
# else:
#       print(f"{num2} is greater")


#5. 
# num=int(input('Enter number'))
# if num%2!=0 :
#     print(num+1) 
# else:
#     print(num**2)

#6 

# strr=input('enter the string')

# if strr[0].lower() not in 'aeiou':
#     print('consonant')
# else:
#     print('not a consonant')

#7 

# strr=input('enter the string')

# if strr[-1].lower() in 'aeiou':
#     print('vowel')
# else:
#     print('not a vowel')

#8. 

# strr=input('enter the string')

# if strr[0].isupper():
#     print(strr.lower())
# else:
#     print(strr.upper())

#9. 

# data= eval(input('enter the data: '))

# if isinstance(data,( int, float, complex, bool, str )):
#     print('varified')




#10. 


# chrr, strr= input("enter the character"), input("enter the string")

# if chrr in strr :
#     print(f'{chrr} is present in {strr}')
# else:
#     print(f'{chrr} is not present in {strr}')

#11. 


# ls = eval(input('enter the lsit: '))

# if len(ls)%2==1 and  type(ls[len(ls)//2]) == str and len(ls[len(ls)//2])%2 ==0 and ls[len(ls)//2][0] in 'aeiouAEIOU':
#     print('all condition satified')
# else:
#     print('all condition not satified')