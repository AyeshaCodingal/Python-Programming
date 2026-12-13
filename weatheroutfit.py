temperature = int(input("Enter todays temperature : "))
if temperature < 20:
    outfit = "jacket" 
    print("its cold outside \nWear",outfit)
else:
    outfit = "t-shirt"
    print("its warm today \nWear",outfit)

is_raining = input("is it raining today?  (yes/no) :").lower()
if is_raining == "yes":
    print("Bring an Umbrella")

Wind_speed = int(input("Enter windspeed in km/h : "))
if Wind_speed > 30:
      windbreaker = "yes"
      print("wear windbreaker over your outfit ",outfit)
else:
     windbreaker = "no"
     print(" dont wear windbreaker over your outfit ",outfit)

print("==============WEATHER OUTFIT PICKER================")
print("temperature : ",temperature)
print("Outfit chosen : ",outfit)
print("raining : ",is_raining)
print("Windbreaker needed : ",windbreaker)
print("===================================================")
