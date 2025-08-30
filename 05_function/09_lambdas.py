chai_types = ["light","kadak","ginger","kadak"]
strong_chai = list(filter(lambda chai:chai=="kadak",chai_types))
other_chai = list(filter(lambda others:others !="kadak",chai_types))

print(strong_chai)
print(other_chai)