a = "the quick brown fox the lazy dog the end"
b = a.split()
c ={}
for  i in b:
    if i in c:
        c[i]+=1
    else:
        c[i]=1

    
print(c)