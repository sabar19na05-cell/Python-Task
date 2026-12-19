print("Given a string `Mysore`, remove all vowels and print the resultant string.")
str="mysore"
arr=[]
for i in str:
    if i!="a" and i!="e" and i!="i" and i!="o" and i!="u":
        arr.append(i)
print(arr)

print("ASCII value of each character in a string")
str1="hello"
sum=0
for i in str1:
    s=ord(i)
    sum+=s
if sum%4==0 and sum%5==0:
    print("divisible by both 4 and 5")
else:
    print("NA")

print("reverse the string")
str2="Bangalore"
arr1=[]
for i in range(len(str2)-1,-1,-1):
    arr1.append(str2[i])
print("".join(arr1))

print("if the given string `Java` is a palindrome")
str3="java"
arr2=[]
for i in range(len(str3)-1,-1,-1):
    arr2.append(str3[i])
str4="".join(arr2)
if str3==str4:
    print("Palindrome")
else:
    print("Not a palindrome")

print("Count the number of vowels and consonants in the string `Technology`")
str5="Technology"
c2=0
v2=0
for i in str5:
    if i!="a" and i!="e" and i!="i" and i!="o" and i!="u":
        c2+=1
    else:
        v2+=1
print("Vowels:",v2)
print("Consonnants:",c2)

print("first non-repeating character in the string `developer`.")
str6="developer"
for i in str6:
    if str6.count(i)==1:
        print(i)
        break

print("every occurrence of `a` in the string `Karnataka` with `@`")
str6="karnataka"
string=""
for i in str6:
    if i=="a":
        string=string+"@"
    else:
        string=string+i
print(string)

print(" string `learning` into uppercase and reverse the result.")
a="learning"
b="abcdefghijklmnopqrstuvwxyz"
c="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
upper=""
for i in a:
    for j in range(len(b)):
        if i==b[j]:
            upper=upper+c[j]
arr3=[]
for k in range(len(upper)-1,-1,-1):
    arr3.append(upper[k])
print("".join(arr3))

print("check if two strings are anagrams")
n="listen"
m="silent"
if len(n)!=len(m):
    print("Not a Anagram")
for l in n:
    if l not in m:
        print("Not a anagram")
        break
else:
    print("It is anagram")

print("all digits from the string `abc123xyz456`")
a="abc123xyz456"
total=0
num=0
for i in a:
    if '0'<=i<='9':
        num=ord(i)-ord('0')
        total+=num
print(total)

print("the most frequent character in the string `management`. If there’s a tie, return the smallest lexicographically.")
s = "management"
max_count = 0
result = ""
for i in s:
    count = 0
    for j in s:
        if i == j:
            count += 1
    if count > max_count:
        max_count = count
        result = i
    elif count == max_count:
        if i < result:
            result = i
print(result)

print("Write a program to remove all duplicate characters from the string `Mississippi`")
s = "Mississippi"
result = ""
for i in s:
    if i not in result:
        result = result + i
print(result)

print("Check whether a string contains only unique characters")
s = "Programming"
flag = 0
for i in range(len(s)):
    for j in range(i + 1, len(s)):
        if s[i] == s[j]:
            flag = 1
if flag == 0:
    print("All characters are unique")
else:
    print("Characters are not unique")

print("Extract numbers and find their sum")
s = "hello123world456"
num = ""
total = 0
for i in s:
    if i >= '0' and i <= '9':
        num = num + i
    else:
        if num != "":
            total = total + int(num)
            num = ""
if num != "":
    total = total + int(num)
print(total)

print("Reverse the words in a sentence")
s = "Hello World from Java"
words = s.split()
result = ""
for i in range(len(words)-1, -1, -1):
    result = result + words[i] + " "
print(result)

print("Find the length of the longest substring without repeating characters")
s = "abcabcbb"
maximum = 0
for i in range(len(s)):
    temp = ""
    for j in range(i, len(s)):
        if s[j] in temp:
            break
        else:
            temp = temp + s[j]
    if len(temp) > maximum:
        maximum = len(temp)
print(maximum)

print("Check whether a string is alphanumeric")
s = "abcd1234"
flag = 0
for i in s:
    if not (('a' <= i <= 'z') or ('A' <= i <= 'Z') or ('0' <= i <= '9')):
        flag = 1
if flag == 0:
    print("Alphanumeric")
else:
    print("Not alphanumeric")
print("Replace spaces with underscores")
s = "open ai chat"
result = ""
for i in s:
    if i == " ":
        result = result + "_"
    else:
        result = result + i
print(result)
print("Count the occurrence of each character")
s = "statistics"
for i in range(len(s)):
    count = 0
    if s[i] not in s[:i]:
        for j in s:
            if s[i] == j:
                count = count + 1
        print(s[i], "=", count)

print("Toggle the case of each character")
s = "AbCdeF"
result = ""
for i in s:
    if 'a' <= i <= 'z':
        result = result + chr(ord(i) - 32)
    elif 'A' <= i <= 'Z':
        result = result + chr(ord(i) + 32)
    else:
        result = result + i
print(result)
#Find the smallest and largest substring of length 3
s = "welcometojava"
small = s[0:3]
large = s[0:3]
for i in range(1, len(s)-2):
    sub = s[i:i+3]
    if sub < small:
        small = sub
    if sub > large:
        large = sub
print("Smallest:", small)
print("Largest:", large)

#Check whether a string starts with a vowel and ends with a consonant
s = "Abcdef"
first = s[0].lower()
last = s[-1].lower()
if first in "aeiou" and last not in "aeiou":
    print("Valid")
else:
    print("Not valid")

#Separate letters and numbers
s = "level12345"
letters = ""
numbers = ""
for i in s:
    if '0' <= i <= '9':
        numbers = numbers + i
    else:
        letters = letters + i
print("Letters:", letters)
print("Numbers:", numbers)

#Find all substrings of 'abc'
s = "abc"
for i in range(len(s)):
    for j in range(i+1, len(s)+1):
        print(s[i:j])

#Shift all characters by 2 positions in ASCII
s = "HelloWorld"
result = ""
for i in s:
    result = result + chr(ord(i) + 2)
print(result)

#Reverse odd-index strings and add each pair
input_list = ["12345", "67890", "45678", "13579"]
output_list = []
for i in range(0, len(input_list), 2):
    s = input_list[i]
    rev = ""
    for j in range(len(input_list[i+1])-1, -1, -1):
        rev = rev + input_list[i+1][j]
    total = int(s) + int(rev)
    result = str(total)
    if len(result) > 5:
        result = result[:5]
    output_list.append(result)
print(output_list)

#Multiply even-index strings by 2 and reverse odd-index strings
input_list = ["123", "456", "789", "321"]
output_list = []
for i in range(0, len(input_list), 2):
    num = int(input_list[i]) * 2
    even = str(num)
    odd = ""
    for j in range(len(input_list[i+1])-1, -1, -1):
        odd = odd + input_list[i+1][j]
    result = even + odd
    if len(result) > 6:
        result = result[-6:]
    output_list.append(result)
print(output_list)

#Create a string chain based on the previous string
arr = ["hello", "world", "code", "java"]
result = [arr[0]]
for i in range(1, len(arr)):
    prev = result[i-1]
    current = arr[i]
    last = prev[-1]
    if last in "aeiou":
        current = current + str(len(prev))
    elif last.isalpha():
        current = str(len(current)) + current
    elif last.isdigit():
        rev = ""
        for j in range(len(current)-1, -1, -1):
            rev = rev + current[j]
        current = rev
    result.append(current)
print(result)

#Daily Temperatures
temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
result = []
for i in range(len(temperatures)):
    count = 0
    for j in range(i+1, len(temperatures)):
        if temperatures[j] > temperatures[i]:
            count = j - i
            break
    result.append(count)
print(result)

#Append or prepend the length based on index
input_list = ["123", "4567", "890", "12345"]
output_list = []
for i in range(len(input_list)):
    s = input_list[i]
    n = str(len(s))
    if i % 2 == 0:
        result = s + n
    else:
        result = n + s
    if len(result) > 5:
        result = result[:5]
    output_list.append(result)
print(output_list)

#Replace characters at given indices
s = "hello"
indices = [1, 3]
replacement = "*"
result = ""
for i in range(len(s)):
    if i in indices:
        result = result + replacement
    else:
        result = result + s[i]
print(result)

#. Interleave two lists
arr1 = ["a", "b", "c"]
arr2 = ["1", "2", "3", "4"]
result = []
i = 0
while i < len(arr1) or i < len(arr2):
    if i < len(arr1):
        result.append(arr1[i])
    if i < len(arr2):
        result.append(arr2[i])
    i = i + 1
print(result)