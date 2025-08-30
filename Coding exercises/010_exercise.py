# This function will be tested automatically. 
def generate_numbered_tasks(tasks: list[str]) -> list[str]:
	# Write your code below this line
	
    final_list = []
    for idx, item in enumerate(tasks, start=1):
        add = f"{idx}. {item}"
        final_list.append(add)
    return final_list

pass