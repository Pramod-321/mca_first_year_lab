# Write a program which swap every odd - even position character in
# the string (e.g.Input: 'abcdef' out put: 'badcfe').
# - 1 prevents an IndexError on odd-length strings, and , 2 tells the loop to jump by
# 2 steps at a time instead of 1.
# Here is how each piece works inside range(start, stop, step)
char="pramod"
text=list(char)
for i in range(0,len(text)-1):
    text[i],text[i+1]=text[i+1],text[i]
result="".join(text)
print(result)


