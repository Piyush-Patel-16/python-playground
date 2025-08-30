branch_a_product={"bread","milk","butter","jam"}

branch_b_product={"bread","cheese","butter","ketchup"}

print(branch_a_product)
print(branch_b_product)

union_of_a_and_b = branch_a_product | branch_b_product
print(union_of_a_and_b)

intersection_of_a_and_b = branch_a_product & branch_b_product
print(intersection_of_a_and_b)

not_in_b = branch_a_product - branch_b_product
print(not_in_b)

is_ketchup_there = "ketchup" in branch_a_product
print(is_ketchup_there)

essential_items = frozenset ({"milk","bread","ketchup"})
print(essential_items)


