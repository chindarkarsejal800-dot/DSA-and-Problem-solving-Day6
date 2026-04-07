##Reverse each word in a string
##Logic:Split the string into words,reverse each word,and join them back together,
##sample input:"Hello World"
##Expected Output:"olleH dlroW"

str1 = "Hello World"
str2 = ""
count = 1
for i in range(len(str1)-1):
    if str1[i] == str1[i+1]:
        count += 1
    else:
        str2 = str2 + str1[i] + str(count)
        count = 1
str2 = str2 + str1[-1] + str(count)
print(str2)
