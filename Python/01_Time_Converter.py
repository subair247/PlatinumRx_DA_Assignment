def convert_minutes(n):
    """Converts total minutes into human-readable hrs and minutes."""
    hours = n // 60
    minutes = n % 60
    
    # Professional touch: handle singular/plural for 'hr'
    hr_label = "hr" if hours == 1 else "hrs"
    
    return f"{hours}{hr_label} {minutes}minutes"

# --- REQUIRED TEST CASES FROM PDF --- [cite: 79-81]
print(convert_minutes(130)) # Expected: 2 hrs 10 minutes
print(convert_minutes(110)) # Expected: 1hr 50minutes