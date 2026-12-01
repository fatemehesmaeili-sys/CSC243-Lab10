1111def can_build(note, magazine):
    counts = {}
    for ch in magazine:
        if ch in counts:
            counts[ch] += 1
        else:
            counts[ch] = 1
    for ch in note:
        if ch not in counts:
            return False
        counts[ch] -= 1
        if counts[ch] < 0:
            return False
    return True

note = input()
magazine = input()
if can_build(note, magazine):
    print("Yes")
else:
    print("No")
