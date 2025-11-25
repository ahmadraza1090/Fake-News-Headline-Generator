# Fake News Headline Generator - By "Ahmad Raza"

# importing Random Module 

import random

# Lists of Personalities To Create Fake News Headlines
subjects = [ "Fawad Khan", "Ali Zafar", "Mahira Khan", "Atif Aslam", "Sajal Ali", "Imran Khan", "Nawaz Sharif" ]

# Lists of Actions 
actions = [ "Caught", "Seen", "Spotted", "Arrested", "investigated", "Questioned", "Dances With", "Eats", "Marries" ]

# Lists of Places & Things
places_and_things = [ "In Dubai", "At a Party", "With a Stranger", "In London", "At a Restaurant", "In New York", "In a Car", "On a Yacht" ]

# Creating a Function to Generate Fake News Headlines

while True:

    subject = random.choice(subjects)
    action = random.choice(actions)
    place_and_thing = random.choice(places_and_things)

    headline = f"Breaking News: {subject} {action} {place_and_thing}"

    print("\n" + headline)

    user_input = input("Do You Want To Generate Another Headline? (Yes/No): ")
    if user_input == "No":
        break

# The End - Fake News Headline Generator - By "Ahmad Raza"





