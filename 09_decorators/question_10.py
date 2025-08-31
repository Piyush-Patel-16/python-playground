from functools import wraps

def require_subscription(func):
    
    
    @wraps(func)
    
    
    def wrapper(name,subscription):
        
        
        if subscription == True:
           return func(name,subscription) # yahan par mai return likhna bhul gaya tha hamesha return kara kro good coding habit hoti hai
       
       
        else:
            print("Subscription required.")
            return None
        
        
    return wrapper


@require_subscription


def watch_video(user_name, is_subscribed):
    
    print(f"{user_name} is watching the video.")
    
    

watch_video("Alice", False)   # Output: Subscription required.
watch_video("Bob", True)      # Output: Bob is watching the video.

            