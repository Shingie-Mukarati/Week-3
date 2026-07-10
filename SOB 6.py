"""
Author: Shingirirayi Alec Mukarati
Student ID: M01107446
SOB 6

System Title: Lecture Room Thermostat System

Program Description:
This program simulates a thermostat system used in a university lecture room.
The system compares recorded room temperatures against a desired
temperature set by the user.

If the room temperature is:
- Higher than the desired temperature, the air conditioner turns on.
- Lower than the desired temperature, the heater turns on.
- Equal to the desired temperature, the thermostat remains/turns OFF.

The program uses:
- Integer variables
- String variables
- Boolean variables
- A list data structure
- A for loop
- Conditional statements (if, elif, else)

How to Modify the Program:
- Change the values inside the temperature_readings list to test
  different room temperatures.
- Change the lecture_room_name variable to represent another room.
- The user can enter any reasonable temperature value when prompted to by the system
- Additional temperature readings can be added to the list if needed
"""

#Displaying the name of the system
print("Lecture Room Thermostat System")

#The integer variable stores the temperature the user wants the lecture room to maintain
desired_temperature = int(input("Enter the desired room temperature: "))

#The string variable stores the name of the lecture room
lecture_room_name = "Robotics lab"

#The boolean variable indicates whether the thermostat system is active
system_running = True

#The list data structure stores multiple recorded room temperatures
temperature_list = [18, 22, 26,30, 17, 38, 35]

#This displays the room information
print("Room:", lecture_room_name)
print("Desired Temperature:", desired_temperature)

#The beginning of the loop
#The for loop iterates through all the temperature values in the list
for current_temperature in temperature_list:

    print("Current Temperature:", current_temperature)

    #Comparing the list temperatures to the preset desired temperature
    #The system cools down the room if the room temperature is higher than the desired temperature
    if current_temperature > desired_temperature:
        action = "Cooling"
        print("Room is too hot")
        print("Turning ON air conditioner")
        print(action, "lecture room")

    # The system heats up the room if the room temperature is lower than the desired temperature
    elif current_temperature < desired_temperature:
        action = "Heating"
        print("Room is too cold")
        print("Turning ON heater")
        print(action, "lecture room")

    #The thermostat should not do anything when the room temperature is equal to the desired temperature,
    else:
        action = "Stable"
        print("Temperature is perfect")
        print("Thermostat remains OFF")
    #End of the loop

#The system stops running after all the readings in the list have been processed
system_running = False

#Displaying that the system has finished processing all the data sets
print("Thermostat system stopped")