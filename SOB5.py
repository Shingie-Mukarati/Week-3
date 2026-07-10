#SOB4 ammendments and implementing a List

print("Lecture Room Thermostat System")

#Variables
desired_temperature = int(input("Enter the desired room temperature: "))    #Setting the desired regulated lecture room temperature (Integer variable)
lecture_room_name = "Robotics lab"          #(Sting variable)
system_running = True                       #(Boolean variable)

#List of recorded room temperatures
temperature_list = [18, 22, 26,30, 17, 38, 35]

print("Room:", lecture_room_name)
print("Desired Temperature:", desired_temperature)

#Using the for loop through the list of provided temperatures because the system should stop after executing through the list
for current_temperature in temperature_list:

    print("Current Temperature:", current_temperature)

    #Compare the list temperatures to the preset desired temperature
    if current_temperature > desired_temperature:
        action = "Cooling"        #The system cools down26 the room if the room temperature is higher than the desired temperature
        print("Room is too hot")
        print("Turning ON air conditioner")
        print(action, "lecture room")

    elif current_temperature < desired_temperature:
        action = "Heating"      #The system heats up the room if the room temperature is lower than the desired temperature
        print("Room is too cold")
        print("Turning ON heater")
        print(action, "lecture room")

    else:
        action = "Stable"
        print("Temperature is perfect") #When the room temperature is equal to the desired temperature, the thermostat should not do anything
        print("Thermostat remains OFF")

system_running = False

print("Thermostat system stopped")