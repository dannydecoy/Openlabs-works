print("volume of a cylinder")
print()
h=float(input("Enter your value for height:"))
print(f"the height(h)= {h}cm")
r=float(input("Enter your value for radius:"))
print(f"the radius(r)= {r}cm")
π=float(input("Enter your value for π:" ))
print(f" the π= {π}")
volume_of_a_cylinder= ("V=πr²h")
print(f"the formula for volume is {volume_of_a_cylinder} and we take π={π}")

list=(π,h,r)
π=(list[0])
r=(list[2])**2
V=π*r*(list[1])
print(V)
print()

