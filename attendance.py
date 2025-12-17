# A dictionary to store the current status of each number (student)
# Possible values: 'Present', 'Absent'
attendance_status = {}

# A dictionary to track the number of consecutive calls for a number
# This resets when a different number is called.
call_count = {} 
# 

def process_call(number):
    """
    Processes a number call and updates its attendance status based on 
    the single/double call rule.
    """
    global attendance_status
    global call_count

    print(f"\n--- Processing Call: {number} ---")

    # 1. Check if the number has been called before
    if number not in attendance_status:
        # First-ever call for this number: Initialize as Present and set count to 1
        attendance_status[number] = 'Present'
        call_count[number] = 1
        print(f"✅ {number} is marked **Present** (First call).")
        # Clear other counts to ensure double-call logic only applies consecutively
        for key in list(call_count.keys()):
            if key != number:
                call_count[key] = 0
        return

    # 2. Check for consecutive call
    if call_count.get(number, 0) == 1:
        # This is the second consecutive call for the same number
        attendance_status[number] = 'Absent'
        call_count[number] = 2  # Set to 2 to prevent triple-call from doing anything for now
        print(f"🛑 {number} is marked **Absent** (Second consecutive call).")
        # Clear other counts
        for key in list(call_count.keys()):
            if key != number:
                call_count[key] = 0
        return
        
    # 3. Handle a new call for a number that was already Absent or its count was reset
    elif attendance_status[number] == 'Absent' or call_count.get(number, 0) == 2:
        # If the number was Absent (count 2), or its count was reset
        # A single call marks it Present again
        attendance_status[number] = 'Present'
        call_count[number] = 1
        print(f"✅ {number} is marked **Present** (Single call to toggle from Absent).")
        # Clear other counts
        for key in list(call_count.keys()):
            if key != number:
                call_count[key] = 0
        return
    
    # 4. Handle a new number being called (resets count for all others)
    else:
        # If a different number was called before, the count for this number is 0.
        # This is the single call, marking Present.
        attendance_status[number] = 'Present'
        call_count[number] = 1
        print(f"✅ {number} is marked **Present** (Single call).")
        # Clear other counts
        for key in list(call_count.keys()):
            if key != number:
                call_count[key] = 0
        return


# --- Example Usage ---

print("Initial Status:", attendance_status)

# Scenario 1: Number 1 is called once -> Present
process_call(1)
print(f"Current Status: {attendance_status}") 

# Scenario 2: Number 2 is called once -> Present (Interrupts 1's count)
process_call(2)
print(f"Current Status: {attendance_status}")

# Scenario 3: Number 1 is called again (single call) -> Present (No change, one call so far)
process_call(1)
print(f"Current Status: {attendance_status}")

# Scenario 4: Number 1 is called again (double call) -> Absent
process_call(1)
print(f"Current Status: {attendance_status}") 

# Scenario 5: Number 1 is called again (single call) -> Present (Toggles back)
process_call(1)
print(f"Current Status: {attendance_status}")

# Scenario 6: Number 3 is called once -> Present
process_call(3)
print(f"Current Status: {attendance_status}")
    