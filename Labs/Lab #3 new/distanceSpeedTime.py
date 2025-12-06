#Definition :  Time is the ongoing, irreversible sequence of events from the past, through the present, to the future, measured in units like seconds or hours
#CITATION - URL: https://www.physicsclassroom.com/class/1dkin/lesson-1/acceleration
#CITATION - AUTHOR: The physics classroom 
#CITATION - Date writen/ posted: not said 
#CITATION - Date Accessed: 9/11/2025



def distance_calc(speed,time):
    distance=speed*time
    return distance

def main():
    speed=int(input("Please enter speed number: "))
    time=int(input("Please enter a time number: "))
    distance_val=distance_calc(speed,time)
    print(distance_val)

if __name__ == "__main__":
    main()