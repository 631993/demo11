
#permutation of a string
def permute(s, l, r):
    if l == r:
        print("".join(s))
    else:
        for i in range(l, r + 1):
            s[l], s[i] = s[i], s[l]  # swap
            permute(s, l + 1, r)
            s[l], s[i] = s[i], s[l]  # backtrack
string = "ABC"
n = len(string)
permute(list(string), 0, n - 1)     
#permutation of a list
def permute_list(lst, l, r):
    if l == r:
        print(lst)
    else:
        for i in range(l, r + 1):
            lst[l], lst[i] = lst[i], lst[l]  # swap
            permute_list(lst, l + 1, r)
            lst[l], lst[i] = lst[i], lst[l]  # backtrack
list1 = [1, 2, 3]
n = len(list1)  
permute_list(list1, 0, n - 1)
#permutation of a number    
def permute_number(num, l, r):
    if l == r:
        print("".join(num))
    else:
        for i in range(l, r + 1):
            num[l], num[i] = num[i], num[l]  # swap
            permute_number(num, l + 1, r)
            num[l], num[i] = num[i], num[l]  # backtrack