from functools import wraps

def require_editor(func):
    @wraps(func)
    
    def wrapper(user_role):
        if user_role.lower() != "editor":
            
        #if user_role not in "editorEditor":
            print("Access denied : Editors only.")
            return None
        else:
            print("Editor access granted.")
            return func(user_role)
    return wrapper

@require_editor
def edit_article(user_role):
    print("Editing article...")

edit_article("guest")       # Output: Access denied: Editors only.
edit_article("Editor")      # Output: Editor access granted. \n Editing article...
edit_article("editor")      # Output: Editor access granted. \n Editing article...
