#Definition :  the rate at which an object changes its velocity 
#CITATION - URL: https://www.physicsclassroom.com/class/1dkin/lesson-1/acceleration
#CITATION - AUTHOR: The physics classroom 
#CITATION - Date writen/ posted: not said 
#CITATION - Date Accessed: 9/11/2025


def calc_finalVelocity(initialVelocity, acceleration,time):
    final_velocity=initialVelocity+(acceleration*time)
    return final_velocity

def main():
    initialVelocity=int(input("Enter initial Velocity in m/s: "))
    acceleration = int(input("Enter an acceleration: "))
    time=int(input("Enter a time: "))
    finalVelocity_val=calc_finalVelocity(initialVelocity, acceleration, time)
    print(finalVelocity_val)

if __name__ == "__main__":
    main()