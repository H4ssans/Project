import json
import os

FILE_NAME = "students.json"

def save_data(student_list):
    # converts student objects to dictionaries for json saving
    data = []
    for s in student_list:
        data.append({
            "name": s.name,
            "student_id": s.get_student_id(),
            "course": s.course,
            "year": s.year
        })
    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=4)

def load_data():
    # returns an empty list if the file doesn't exist yet
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as f:
        return json.load(f)