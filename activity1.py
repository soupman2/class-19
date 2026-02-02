import random

print(random.random())#float 0-1
print(random.randint(1,100))
word="antidisestablishimintarianism"
print(random.choice(word))
list=["apple","orange","lemon"]
print(random.choice(list))

print(random.seed(314159265358979323846264338327))

print(random.random())