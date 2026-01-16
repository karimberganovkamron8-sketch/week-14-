def create_staff_dict(staff_list):
    staff_dict = {}
    for person in staff_list:
        staff_dict[person['emp_id']] = person['department']

    return staff_dict

def audit_submissions(staff_dict, submitted_ids):
    missing_timesheets = set()
    invalid_ids = set()
    for emp_id in staff_dict:
        if emp_id not in submitted_ids:
            missing_timesheets.add(emp_id)
    for emp_id in submitted_ids:
        if emp_id not in staff_dict:
            invalid_ids.add(emp_id)

    return missing_timesheets, invalid_ids

def format_reminders(staff_dict, missing_set):
    reminders = []
    for emp_id in sorted(missing_set):
        message = "REMINDER: Staff #" + str(emp_id) + " (" + staff_dict[emp_id] + ")"
        reminders.append(message)

    return reminders



staff = [
    {'emp_id': 101, 'department': "Sales"},
    {'emp_id': 102, 'department': "IT"},
    {'emp_id': 103, 'department': "HR"}
]

submitted = [101, 103, 500]

staff_dict = create_staff_dict(staff)
missing, invalid = audit_submissions(staff_dict, submitted)
report = format_reminders(staff_dict, missing)

print("Missing Timesheets:", missing)
print("Invalid IDs:", invalid)
print("Report:", report)

            
