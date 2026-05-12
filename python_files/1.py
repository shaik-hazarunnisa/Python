word_count={}

file = open("text.txt","r")

content = file.read()

file.close()

words = content.split()

for word in words :
    if word in word_count:
        word_count[word]+=1
    else :
        word_count[word] = 1
        
print(word_count)
     
 