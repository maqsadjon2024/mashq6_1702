#41
def mavjudmi(lst, n):
    return n in lst

print(mavjudmi([1,2,3,4], 3))

#42
def musbat_yigindi(lst):
    s = 0
    for x in lst:
        if x > 0:
            s += x
    return s

print(musbat_yigindi([-2,5,7,-1,3]))

#43
def strga(lst):
    return [str(x) for x in lst]

print(strga([1,2,3]))

#44
def eng_uzun(lst):
    return max(lst, key=len)

print(eng_uzun(["olma","shaftoli","anor"]))

#45
def anagrammi(a, b):
    return sorted(a) == sorted(b)

print(anagrammi("listen","silent"))

#46
def rotate(lst):
    return [lst[-1]] + lst[:-1]

print(rotate([1,2,3,4]))
