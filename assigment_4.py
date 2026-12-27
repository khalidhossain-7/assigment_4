#Current date_time show

# import datetime

# current = datetime.datetime.now()

# print("Current Date and Time:", current)

import datetime

current = datetime.datetime.now()

print('current data and time', current)

import json

student = {
    "name": "Rahim",
    "age": 20,
    "department": "CSE"
}

result = json.dumps(student)

print(result)