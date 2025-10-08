fruits = ["oranges", "mangoes", "pineapples", "apples", "grapes"]
car_brands = ["toyota", "lexus", "bmw", "mercedes", "audi"]

#modifying elements in an array
fruits[2]= "strawberries"
car_brands[1] = "acura"

print(fruits[2])
print(car_brands[2])

print(fruits)
print(car_brands)

#using the slicing method to modify multiple elements in an array

fruits[1:4]= ["dragon fruits", "kiwi", "peach"]
print(fruits)

car_brands[1:3] = ["aston martin", "Ford"]
print(car_brands)

#adding elements
fruits.append("tangerines") #append allows you to add just 1 elements to your lists
print(fruits)

car_brands.extend(['Kia','Hyundai']) #this is the way of using the extend method. It allows you to add multiple items.
print(car_brands)

fruits.insert(2, "guava") #allows you to insert elements into an array without modifying any.
print(fruits)

fruits.remove("peach") #allows you to remove an element from an array
print(fruits)


#for removing multiple items , we have to use the for loop
removed_items=["dragon fruits", "guava", "kiwi"]

for item in removed_items:
    if item in fruits:
        fruits.remove(item)
print(fruits)

#using pop 




#checking the number of elements in a list
print(len(fruits))


#wanting to merge two lists, follow same principle as using 
fruits.extend(car_brands)
print(fruits)

#membership testing
if "pear"in fruits:
        print("pear is in fruits")
else:
    print("pear is not included")


#we use  functions such as sort and reverse to re-arrange elements in an array
fruits.sort()
print(fruits)

car_brands.reverse()
print(car_brands)


numbers = [1,2,3,4,5,6]
ls =[[2,3],[4,7],[8,9]]

numbers.extend(ls)
print(numbers)

if 5 in numbers:
    print(5+7)
else:
    print("there is nothing like that")

our_number = 12


predefined_number = 16

JAM = ["JJK", "MHA", "DBZ"]
numbers.extend(JAM)

if our_number == predefined_number:
        print("numbers match")
else:
        print("THEY DON'T MATCH!! TRY AGAIN"  ) 
        print(numbers)
       




      









