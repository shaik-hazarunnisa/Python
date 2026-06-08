"""
24.	Generate All Valid IP Addresses from a String
Explanation: Given a string of digits, form all possible valid IP addresses.
Input: "25525511135"
Expected Output: ['255.255.11.135', '255.255.111.35']


"""
s="25525511135"
res=[]

for i in range(1,4):
    for j in range(i+1,i+4):
        for k in range(j+1,j+4):
            if k<len(s):
                a,b,c,d=s[:i],s[i:j],s[j:k],s[k:]
                parts=[a,b,c,d]
                if all(len(p)==1 or (p[0]!="0" and int(p)<=255) for p in parts):
                    res.append(".".join(parts))

print(res)
