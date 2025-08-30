def process_badge_swipes(badge_swipes:list):
    logged_messages = []
    for i in badge_swipes:
        if i == "INVALID":
            logged_messages.append("Skipped invalid badge")
            continue
        elif i == "ALERT":
            logged_messages.append("Security alert: Halting badge check")
            break
        else:
            logged_messages.append(f"Badge accepted: {i}")
    else:
        logged_messages.append("All badges processed successfully")
        
    return logged_messages