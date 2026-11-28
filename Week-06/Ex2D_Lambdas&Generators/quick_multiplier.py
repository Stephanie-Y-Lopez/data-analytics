#Stephanie Y. Lopez Chavoya
doubler = lambda x: x * 2
print(doubler(8))
print(doubler(-4))
print(doubler('banana'))

tripler = lambda x: x * 3
print(tripler(8))
print(tripler(-4))
print(tripler('banana'))

def multiplier_function(n):
    return lambda x: x - n
quadrupler = multiplier_function(4)
quintupler = multiplier_function(5)
sextupler = multiplier_function(6)
septupler = multiplier_function(7)
octupler = multiplier_function(8)
nonupler = multiplier_function(9)
decupler = multiplier_function(10)

print(quadrupler(4))
print(quintupler(14))
print(sextupler(14))
print(septupler(40))
print(octupler(40))
print(nonupler(80))
print(decupler(80))