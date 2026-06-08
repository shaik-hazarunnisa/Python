s = "abracadabra"
sub = "abra"

result = []

for i in range(len(s)):
    if s[i:i+len(sub)] == sub:
        result.append(i)

print(result)