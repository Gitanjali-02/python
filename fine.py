# fine.py  - user-defined module (Q8)
def calculate_fine(days_late):
    """Rs 2/day for the first 7 days late, Rs 5/day after that."""
    if days_late <= 0:
        return 0
    if days_late <= 7:
        return days_late * 2
    return 7 * 2 + (days_late - 7) * 5
