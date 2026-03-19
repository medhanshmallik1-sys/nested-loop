s = str(input("please enter your own word: "))
char = str(input("please enter the character you want to count: "))
i = 0
count = 0
while(i < len(s)):
    if(s[i] == char):
        count = count + 1
    i = i + 1
print("The total number of times", char, "has occured = ", count)
