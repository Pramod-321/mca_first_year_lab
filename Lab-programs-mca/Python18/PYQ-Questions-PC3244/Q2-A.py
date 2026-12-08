def reverse_word():
    s=input("enter the word here")
    for word in s.split():
        print(word[::-1],end="")
reverse_word()
