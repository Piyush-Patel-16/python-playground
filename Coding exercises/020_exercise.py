photography_club = {"Alice","Bob","Charlie","Diana"}
music_club = {"Bob","Ella","Charlie","Frank"}

print(photography_club)
print(music_club)

union_of_both_sets = photography_club | music_club
print(union_of_both_sets)

intersection_of_both_sets = photography_club & music_club
print(intersection_of_both_sets)

print(f"Is Ella in photography club:{'Ella' in photography_club}")

core_members = frozenset({"Alice","Bob","Charlie"})

print(core_members)

