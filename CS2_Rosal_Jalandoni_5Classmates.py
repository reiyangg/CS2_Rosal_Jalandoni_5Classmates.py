users = [
    {"ID": "Student1", "Nickname": "Ace", "Age": 22, "Favorite Color": "Blue"},
    {"ID": "Student2", "Nickname": "Sunny", "Age": 25, "Favorite Color": "Yellow"},
    {"ID": "Student3", "Nickname": "Shadow", "Age": 19, "Favorite Color": "Black"},
]

for user in users:
  for key, value in user.items():
    print(f"{key}: {value}")
  print("-" * 20) 
