# set  - Collection of unordered items
# ----
#   |-> is not index based
#   |-> is not key:value pair
#   |-> not allows duplicate item


s = {'K1','K2',10,20,10,10,10,20,10,10,'K1','V1','K2'}
print(type(s),len(s))
print(s)

s= {'r1',10,57,7,8,9}
s.add(20)
s.remove(57)
s.pop()
print(s)

# union            |    <or>  union()
# intersection     &     <or> intersection()
# difference       -     <or>  difference()
# symmetric_difference   ^  <or> symmetric_difference()

s1 = {1,2,3,4}
s2 = {3,4,5,6}

print("Union:", s1 | s2)
print("Intersection:", s1 & s2)
print("Difference:", s1 - s2)
print("Symmetric Difference:", s1 ^ s2)

print("Union (using method):", s1.union(s2))
print("Intersection (using method):", s1.intersection(s2))
print("Difference (using method):", s1.difference(s2))
print("Symmetric Difference (using method):", s1.symmetric_difference(s2))



