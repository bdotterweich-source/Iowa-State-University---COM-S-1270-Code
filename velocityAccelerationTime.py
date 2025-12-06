#Definition :  the rate at which an object changes its velocity 
#CITATION - URL: https://www.physicsclassroom.com/class/1dkin/lesson-1/acceleration
#CITATION - AUTHOR: The physics classroom 
#CITATION - Date writen/ posted: not said 
#CITATION - Date Accessed: 9/11/2025


initial_velocity= int(input("Enter initial_velocity: "))
acceleration = int(input("Enter acceleration: "))
time = int(input("Enter time: "))


final_velocity = initial_velocity + (acceleration * time)

print(f"The velocity acceleration time is: {final_velocity}")