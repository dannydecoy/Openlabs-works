#for removing multiple items , we have to use the for loop
removed_items=["dragon fruits", "guava", "kiwi"]

for item in removed_items:
    if item in fruits:
        fruits.remove(item)
print(fruits)