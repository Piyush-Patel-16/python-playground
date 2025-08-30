def mark_late_submission(list:list):
    late_submission = []
    for i in list:
        late_submission.append(f"Late Submission: {i}")
    return late_submission


print(mark_late_submission(["Saksham","Kshitij","Rudra","Piyush","Arnav"]))