def fruits():
    yield 'Banana' #
    yield 'mango'
    yield 'apple'

Basket=fruits()

print(next(Basket))
print(next(Basket))
print(next(Basket))
#You use next() when you want manual control over when to get the next item,
# rather than rushing through all items at once with a for loop.