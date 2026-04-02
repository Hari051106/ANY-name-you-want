def repeat(x):
    d = x.split()
    word = {}
    for i in d:
        if i in word:
            word[i] += 1
        else:
            word[i] = 1
    for x,y in word.items():
        if(y>1):
            return x

s = input(":")
st = repeat(s)
print(st)