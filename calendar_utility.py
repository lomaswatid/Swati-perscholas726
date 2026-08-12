import calendar
import datetime


# Ask the user for a year and month
year = int(input("Enter a year (example: 2025): "))
month = int(input("Enter a month (1-12): "))

# Display the calendar
print("\n--- CALENDAR ---")
print(calendar.month(year, month))

# Get today's date
today = datetime.date.today()

print("--- TODAY'S DATE ---")
print(today)

# Check if today is in the selected month and year
if today.year == year and today.month == month:
    month_name = calendar.month_name[month]

    print(
        f"Today is {month_name} {today.day}, {today.year}."
    )
else:
    print("Today is not in the selected month and year.")