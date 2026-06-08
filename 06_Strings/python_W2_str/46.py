s = "abcdeFGhiJK"
sub = "FG"

index = s.find(sub)

if index != -1:
    result = s[:index + len(sub)]
else:
    result = s

print(result)