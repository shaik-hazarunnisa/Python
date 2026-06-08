def count_distinct_substrings(s):
    n = len(s)
    substr_hashes = set()

    base = 31
    mod = 10**9 + 7

    for i in range(n):
        hash_val = 0
        power = 1
        
        for j in range(i, n):
             hash_val = (hash_val + (ord(s[j]) - ord('a') + 1) * power) % mod
            power = (power * base) % mod
            
            substr_hashes.add(hash_val)

    return len(substr_hashes)

s = "abc"
print(count_distinct_substrings(s))