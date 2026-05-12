#3.	Using only loops, print all prime numbers between 2 and n (n is user input).
n = int(input("Enter a num"))
cnt=0
for i in range(2,n):
    cnt=0
    for j in range(2,i):
        if i%j==0:
            cnt += 1
    if cnt==0:
        print(i,"is prime num")
            
    
    
