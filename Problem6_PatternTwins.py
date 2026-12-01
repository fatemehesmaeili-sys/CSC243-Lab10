def same_pattern(a, b):
    if len(a) != len(b):
        return False
    a_to_b = {}
    b_to_a = {}
    for i in range(len(a)):
        x = a[i]
        y = b[i]
        if x in a_to_b and a_to_b[x] != y:
            return False
        if y in b_to_a and b_to_a[y] != x:
            return False
        a_to_b[x] = y
        b_to_a[y] = x
    return True

a = input()
b = input()
if same_pattern(a, b):
    print("Yes")
else:
    print("No")
