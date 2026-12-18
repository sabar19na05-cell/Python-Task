list1={1,2,3,3,4}
print(list1)
print("Remove duplicates from a list")
list=[1,2,3,3,4]
s=set(list)
print(s)

print("count the unique words in a sentence")
sen="hi hello how where"
senn=sen.split()
list=[]
for i in senn:
    if i not in list:
        list.append(i)
l=len(list)
print(l)

print("Find the common elements")
set1={1,2,3,4}
set2={2,3,4,5}
ss=set1 & set2
print(ss)

print("Find the vowels present in a string")
str="helloworld"
var=('a','e','i','o','u')
for i in str:
    if i in  var:
        print(i)

print("Check all the characters in a string are unique")
str1="hello"
ls=set()
flag=0
for i in str1:
    if i in ls:
        flag=1
        break
    else:
        ls.add(i)
if flag==1:    
    print("Characters are not unique")
else:
    print("All characters are unique")

print("Find the missing number in a set from 1 to n")
n=7
set2={1,3,4,5,6}
set1=set(range(1,n+1))
diff=set1-set2
print(diff)

print("Find the first repeated element in a set")
list4=[2,3,4,4,5,5,6]
set5=set()
for i in list4:
    if i in set5:
        print(i)
        break
    else:
        set5.add(i)

print("Check wheather a string is pangram")
str3="sdfghjklcvmneudks"
set5=set()
for i in str3:
    if i!=" ":
        set5.add(i)
if len(set5)==26:
    print("It is Pangram")
else:
    print("It is not a Pangram")



