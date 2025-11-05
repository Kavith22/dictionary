text = open('t/text.txt')
dictionary={}
t=text.readlines()
n=len(t)

for i in range(n):
    new=(t[i].strip())
    print(new)
    if new not in dictionary:
        dictionary[new]=1
    else:
        dictionary[new]=dictionary[new]+1
    
print(dictionary)