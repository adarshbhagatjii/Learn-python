# while loops :--------------

# i=1
# while i<=10:
#     print(i)
#     i+=1
# print('end')


# strr='hello buddy'
# i=0
# while i<len(strr):
#     print(strr[i])
#     i+=1

# i=ord('a')
# while i<=ord('z'):
#     print(chr(i), end=' ')
#     i+=1

# q1. 

# i=ord('a')
# while i<=ord('z'):
#     print(chr(i), end=' ')
#     i+=1


# Q2. 

# i=ord('a')
# while i<=ord('z'):
#     print(chr(i), end=' ')
#     print(chr(i-32), end=' ')
#     i+=1


# 3. 

# i=1
# while i<=50:
#     if i%2==0:
#         print(i, end=' ')
#     i+=1

# 4. 


# ls= eval(input('enter the list: '))
# i=0
# while i<len(ls):
#     print(ls[i]**2, ls[i]**0.5, end=' ')
#     i+=1


# i=50
# while i>=1:
#     print(i, end=' ')
#     i-=2

# 5. 

# strr=input('Enter the values: ')
# chrr=input('Enter the character: ')
# i=0
# count=0
# while i<len(strr):
#     if chrr==strr[i]:
#         count+=1
#     i+=1
# print(count)

# n. 
# num=int(input('Enter the number: '))
# i=1
# fact=1
# while i<=num:
#     fact*=i
#     i+=1
# print(fact)

# n2 
# strr=input('Enter the values: ')
# chrr=input('Enter the character: ')
# idx=[]
# i=0
# while i<len(strr):
#     if strr[i] == chrr:
#         idx.append(i)
#     i+=1
# if idx:
#     print(f'{chrr} is present at index',idx)
# else:
#     print('not present in the list')

# 6.

# strr=input('enter the string: ')

# i=0
# while i<len(strr):
#     print(strr[i], end=' ')
#     i+=2

# 7. 

# evenls=[]
# oddls=[]
# i=1
# while i<100:
#     if i%2==0:
#         evenls.append(i)
#     else:
#         oddls.append(i)
#     i+=1

# print('evenlist=',evenls)
# print('oddlist=',oddls)


# 8. 

# num=int(input('enter the number: '))

# i=1
# while i<=10:
#     print(f'{num} * {i} = {num*i}')
#     i+=1
    

# 9. 

# l=['vaidegi', 'rahul', 'shyam', 'jai', 'veer', 'apple', 'vansh', 'elephant', 'maya', 'umbrella']
# i=0
# while i<len(l):
#     if len(l[i])%2==0:
#         print(l[i], end=' ')
#     i+=1

# 10. 

# ls=eval(input ('enter the list: '))



# i=0
# while i<len(ls):
#     if type(ls[i])==list or type(ls[i])==set or type(ls[i])==dict or type(ls[i])==tuple :
#         print(ls[i], type(ls[i]))
#     i+=1

# 11. 



# l=['vaidegi', 'rahul', 'shyam', 'jai', 'veer', 'apple', 'vansh', 'elephant', 'maya', 'umbrella']
# i=0
# while i<len(l):
#     if l[i][0].lower() in 'aeiou':
#         print(l[i], end=' ')
#     i+=1


# N. 

        
# l=['vaidegi', 'rahul', 'shyam', 'jai', 'veer', 'apple', 'vansh', 'elephant', 'maya', 'umbrella']
# i=0
# out=[]
# while i<len(l):
#     if 'a'<= l[i][0] <='z':
#         l[i]=l[i].replace(l[i][0], chr(ord(l[i][0])-32) , 1)
#         out.append(l[i].capitalize())
#     i+=1
# print(l)
# print(out)


# 12  

# ls=eval(input('Enter the list : '))
# sum=0
# i=0
# while i<len(ls):
#     if type(ls[i])in [int, float, bool, complex]:
#         sum+=ls[i]
#     i+=1
# print(sum)



#13 

# num1=int(input('Enter lower range: '))
# num2=int(input('Enter higher range: '))
# ls=[]

# while num1<num2:
#     if num1%5==0 and num1%7==0:
#         ls.append(num1)
#     num1+=1
# print(sum(ls))

#14.   

# strr=input('Enter the string : ')
# newstrr=''
# i=0
# while i<len(strr):
#     if strr[i] in 'aeiouAEIOU' or '0'<= strr[i] <='9':
#         newstrr+=strr[i]
#     i+=1
# print(newstrr)

#15. 

# s1='010110100000111'
# s2='001001101111001'
# if len(s1)==len(s2):
#     i=0
#     count=0
#     while i<len(s1):
#         if s1[i]==s2[i]:
#             count+=1
#         i+=1
#     print(count)
# else:
#     ('String is of different length')




#16.   


# ls=['red', 'green', 'yellow','red', 'orange', 'orange']
# d={}
# i=0
# while i<len(ls):
#     if ls[i] not in d:
#         d[ls[i]] =1
#     else:
#         d[ls[i]] +=1
#     i+=1
# print(d)

#17.  

# num=int(input("enter the number: "))

# count=0
# i=1
# while i<=num:
#     if num%i==0:
#         count+=1
#     i+=1
# if count==2:
#     print(f'{num} is a prime no ')
# else:
#     print(f'{num} is not a  prime no ')

#18.  

# num = int(input('enter the number: '))
# reverse=0
# while num>0:
#     lastdigit=num%10
#     reverse=reverse*10 + lastdigit
#     num//=10
# print(reverse)


# strr='rander'
# first=0
# last=len(strr)-1
# pallindrome=True
# while first<last:
#     if strr[first]!=strr[last]:
#         pallindrome=False
#         break
#     else:
#         first+=1
#         last-=1
# if pallindrome:
#     print('pallindrome')
# else:
#     print('not a pallindrome')


# strr='aaaa'
# start=0
# end=len(strr)-1
# while start<end:
#     if strr[start]!=strr[end]:
#         print('Not a pallindrome ')
#         break
#     start+=1
#     end-=1
# else:
#     print('Pallindrome')

        
# num = int(input('enter the number: '))
# reverse=0
# while num>0:
#     lastdigit=num%10
#     reverse=reverse*10 + lastdigit
#     num//=10
# print(reverse)




# strr='hellohai'
# i=0
# while i<len(strr):
#     if strr[i] in strr[i+1:]:
#        strr= strr.replace(strr[i],'_') 
#     i+=1
# print(strr)

# strr='hellohai'
# d={}
# i=0
# while i<len(strr):
#     if strr[i] not in d:
#         d[strr[i]] =1
#     else:
#         d[strr[i]] +=1
#     i+=1

# j=0
# newstr=''
# while j<len(strr):
#     if d[strr[j]]>1:
#         newstr+='_'
#     else:
#         newstr+=strr[j]
#     j+=1
# print(newstr)


# ls=eval(input('Enter the list: '))
# i=0
# while i<len(ls):
#     if bool(ls[i]):
#         print(ls[i], end=' ')
#     i+=1