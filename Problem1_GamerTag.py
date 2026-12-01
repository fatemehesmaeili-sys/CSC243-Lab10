def make_tag(first, last):
    tag = (first[:3] + last[-2:]).lower()
    return tag[0].upper() + tag[1:]

first = input()
last = input()
print(make_tag(first, last))
