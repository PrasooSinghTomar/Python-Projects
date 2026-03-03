# #string concatenation (How to put strings together)
# #suppose we want to create a string that says "subscribe to ____"

# youtuber = "Prason Tomar" #some string variable

# #Ways to do this
# print("Subscribe to " + youtuber) #1. using concatenation
# print("subscribe to {}".format(youtuber)) #2. using the format method
# print(f"subscribe to {youtuber}") #3. using an f-string (python 3.6+)

Adjective = input("Adjective: ")
Verb1 = input("Verb: ")
Verb2 = input("Verb2: ")
famous_person = input("Famous Person: ")    

madlib = f"Computer programming is so {Adjective}! It makes me so excited all the time because I love to {Verb1} \
stay Hydrated and {Verb2} like you are a {famous_person}!"

print(madlib)