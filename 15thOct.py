this_tuples=(3, "oranges", [2,[23,4]])

#destructuring
num,fruits,lists=this_tuples
print(num,fruits,lists)

print(f'the value is {num}')


fav_titles=("Got", 455, "Nemisis")
verb,num,noun=fav_titles
print(verb,num,noun)

print(f'I have a {noun}')


#accessing elements based on tupules
print(this_tuples[2][1][0])

this_tuple=(13,"students", [ [2,4], [0,[6,4]] ,[5,6] ,[1,[0,[6,[2,3]]]] ] )
print(this_tuple[2][3][1][1][1][1]+15)

this_tuple[2][3][1][1][1][1]=6
print(this_tuple)


#Dictionaries
person1={
    "first_name" : "Lucy",
    "Last_name"  : "Blank",
    "age" : 12,
    "city":"Ashaiman",
    "hobbies": ["singing", "dancing", "eating"]
}


#accessing properties of person 1 using keys
print(person1.get("age"))
print(person1.get("Last_name"))
print(person1["hobbies"][2])
print(person1.get("city"))
print(person1.get("hobbies")[2])
print(person1.__delitem__("city"))


 
