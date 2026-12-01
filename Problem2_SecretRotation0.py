        return word[k:] + word[:k]
word = input()
k = int(input())
secret = rotate(word, k)
print(secret)
print(rotate(secret, len(word) - k))
