def assign_project_report(list1:list,list2:list):
    assigned_projects_list = []
    for team_member, project in zip(list1,list2):
        assigned_projects_list.append(f"{team_member} is working on {project}")
    return assigned_projects_list
