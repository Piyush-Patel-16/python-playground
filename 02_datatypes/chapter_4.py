#BOOLEAN_
#TRUE == 1
#FALSE == 0
is_boiling=True
stir_count=5
total_actions= is_boiling+stir_count # upcasting

print(f"total actions:{total_actions}")

is_there_milk=0

print(f"is there milk ?{bool(is_there_milk)}")


water_hot= True
tea_added= False

can_serve= water_hot and tea_added

print(f"can serve chai?:{can_serve}")

tea_added=True
can_serve= water_hot and tea_added

print(f"can serve chai?:{can_serve}")
