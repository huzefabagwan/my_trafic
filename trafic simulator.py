
while True:
    trafic_light_color = input("enter your choice(yellow ,  red ,  green) = ").lower()
    if trafic_light_color == "red":
        print("stop")
    elif trafic_light_color == "yellow":
        print("slow")
    elif trafic_light_color == "green":
        print("go fast ")
    else:
        print("enter your corect input")