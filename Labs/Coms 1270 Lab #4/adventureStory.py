#Brooke Dotterweich    9/25/2025
#This code creates a short and interactive story using if statements



def main():
    print("You are on your way home but took a wrong turn and now you are in the middle of a forest.")
    direction = input("What direction do you want to go? [left],[right], or [forward]")
    if direction == "left":
        print("You turn left and walk for a bit unill you encounter a dog.")
        dog = input("do you [pet] the dog or [run] away it?")
        if dog == "pet":
            bone = input("The dog likes you and gives you a bone! Do you [take it] or [leave it]?")
            if bone == "take it":
                follow = input("You take the bone and the dog leads you out of the forest! You then find your way home.")
            elif bone == "leave it":
                print("You leave the bone and start walking away from him and find an exit. You have to walk an extra hour to walk back to your house.")
        elif dog == "run":
            trip = input("You run away from the dog but you trip and fall. Do you just [lay] there or [get] up and keep running?")
            if trip == "lay":
                print("You just lay there on the ground but the dog comes back and helps you. He leads you out of the forest and you find your way home!")
            elif trip == "get":
                print("You get up but feel a little dizzy. You keep walking until you find an exit but you still dont know where you are. You have to walk an hour and eventually find your home.")
    if direction == "right":
        print("you turn right but you encounter a lake.")
        lake = input("Do you walk [around] the full lake or [swim] in it to get through it faster?")
        if lake == "around":
            hike = input("You walk around the lake but get your shoes all dirty. as you go to wipe your shoes off, you see a cave. do you [enter] or [walk] around it?")
            if hike == "enter":
                light = input("ou walk in the cave and start to see light. you keep walking and realize you found an exit and make your way back home!")
            elif hike == "walk":
                print("You walk around the cave and follow a trail that you fine. You keep following it until you realize that it is an exit. You exit the forest and find you way home!")
        elif lake == "swim":
            swamp = input("You start swimming in it onlt to realize you have been caught in a seaweed. Do you start trying to [pull] it off, or keep [swimming] in hopes it comes off?")
            if swamp == "pull":
                print("You successfully pull the seaweed off and swim across the lake. As you get to the other side, you see the exit to the forest. You exit and find your way home!")
            elif swamp == "swimming":
                print("You try to swim but it doesn't work. You feel something else on your foot and its a mermaid pulling the seaweed off for you. You become free and swim across the lake and find your way back home!")
    if direction == "forward":
        print("You walk forward but encounter a strange shadow.")
        shadow = input("Do you [approach] the strange shadow or try to [avoid] it?")
        if shadow == "approach":
            bear = input("You approach the strange looking shadow and realize its a bear! Do you run the [opposite] way or try to [sneak] around it?")
            if bear == "opposite":
                print("You run as fast as you can the opposite direction until you find a road. You realize you found an exit to the forest and find your way home!")
            elif bear == "sneak":
                print("You try to sneak around but step on a branch. The bear hears you but instead of eating you, he helps you find your way out of the forest. You get home safely because of the bear!")
        elif shadow == "avoid":
            hole = input("You try to avoid the shadow but didn't pay attention and fell in a hole. Do you try to [climb] back up or keep going [down] the hole?")
            if hole == "climb":
                print("You try to climb back up the hole but you feel something help you up. You look and realize a fairy is helping you go up. The fairy helps your find your way home!")
            elif hole == "down":
                print("You keep going down the hole and realize it actually teleports you out of the forest. You get out and find your way home!")



if __name__ == "__main__":
    main()
                


