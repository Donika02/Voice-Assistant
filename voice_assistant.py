import datetime

print("Simple Voice Assistant")
command = input("Enter command (hello/time/date): ").lower()

if command == "hello":
    print("Hello, welcome!")
elif command == "time":
    current_time = datetime.datetime.now().strftime("%H:%M:%S")
    print("Current time is:", current_time)
elif command == "date":
    current_date = datetime.datetime.now().strftime("%d-%m-%Y")
    print("Today's date is:", current_date)
else:
    print("Sorry, command not found")