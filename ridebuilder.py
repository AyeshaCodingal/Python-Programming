print("="*35)
print("WELCOME TO RIDE BUILDER !")
print("="*35)
name = input("Enter your name : ")
destination = input("Enter your destination :")
print("="*35)
print("Select your ride")
print("="*35)
print("1. Bike")
print("2. Car")
print("="*35)

ride = input("Enter choice in words :").strip().capitalize()
print("="*35)
print("Name :",name)
print("Destination :",destination)
if ride == "Bike" :
    print("="*35)
    print("1. Scooty")
    print("2. Honda")
    print("="*35)
    bike = input("Enter choice in words :").strip().capitalize()
    if bike == "Scooty":
        print("You picked :",bike)
        print("Top speed : 50km/h")
    else:
        print("You picked :",bike)
        print("Top speed : 50km/h")
elif ride == "Car" :
        print("="*35)
        print("1. SUV")
        print("2. Exter")
        print("="*35)
        car = input("Enter choice in words :").strip().capitalize()
        if car == "Suv":
                print("You picked :",car)
                print("Top speed : 50km/h")
        else:
                print("You picked :",car)
                print("Top speed : 50km/h")   

else:
      print("Enter Valid Choise.")      

