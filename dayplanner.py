print("==============Smart Day School Planner==============")
print("Answer 3 quick questions and i will plan your day.")

day = input("What is the day today ?  (Monday to Sunday) : ").strip().capitalize()
weather = input("What is the weather todat ? (Sunny / Rainy / Cloudy)").strip().lower()
homework = input("Is your homework done ? (yes/no)").strip().lower()

print("=================Your Plan For ",day,"==================")
print("-"*40)

if day in("Saturday","Sunday"):
    print("Day type : Weekend - enjoy your free time!")
elif day == "Monday":
    print("Day type : first day of the week")
elif day == "Friday":
    print("Day type : Last day of school")
elif day in ("Tuesday","Wednesday","Thursday"):
    print("Day type : Regular school days")
else:
    print("Day type : Day not recognised")

if weather == "sunny" and homework == "yes":
    print("After school : Head to park")

if weather == "rainy" or weather == "cloudy":
    print("Weather tip : Take umbrella with you")

if not(homework == "yes"):
    print("homework : not done yet. Finish it and then play")

print("===================Plan Complete===================")


  


