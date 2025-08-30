def numbered_shopping_list(list:list):
    numbered_list = []
    for i ,j in enumerate(list,start=1):
        numbered_list.append(f"{i}) {j}")
    return numbered_list

# ENUMERATE GIVE A TUPLE WITH OBJECTS NUMBERED WITH THEIR INDEX NO.
