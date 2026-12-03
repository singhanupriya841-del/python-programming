import random
M=[5,10,15,20,25,30]
for i in range(1,3):
    first=random.randint(2,5)-1
    sec=random.randint(3,6)-2
    third=random.randint(1,4)
    print(M[first],M[sec],M[third],sep='#')
