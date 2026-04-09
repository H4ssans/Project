from models.undergraduate import Undergraduate
from exceptions import InvalidIDError
import database

def start_app():
    # load saved students when the app boots up
    raw_data = database.load_data()
    students = []
    for item in raw_data:
        students.append(Undergraduate(item["name"], item["student_id"], item["course"], item["year"]))

    while True:
        print("\n--- university management system ---")
        print("1. add student")
        print("2. show all students")
        print("3. search student by id")
        print("4. delete student")
        print("5. save and exit")

        choice = input("choose 1-5: ")

        if choice == '1':
            name = input("name: ")
            sid = input("id: ")
            course = input("course: ")
            year = input("year: ")
            
            # try to add student, but catch the error if id is invalid
            try:
                new_s = Undergraduate(name, sid, course, year)
                new_s.set_student_id(sid)
                students.append(new_s)
                print("added!")
            except InvalidIDError as e:
                print("error: {}".format(e))

        elif choice == '2':
            for s in students:
                print(s.show_info())

        elif choice == '3':
            search_id = input("enter id to find: ")
            found = False
            # loops through to find a matching id
            for s in students:
                if s.get_student_id() == search_id:
                    print("found: " + s.show_info())
                    found = True
            if not found: print("not found.")

        elif choice == '4':
            del_id = input("enter id to delete: ")
            # rebuilds list keeping everyone except the deleted id
            students = [s for s in students if s.get_student_id() != del_id]
            print("student removed if id existed.")

        elif choice == '5':
            # save data to json before quitting
            database.save_data(students)
            print("data saved. exiting")
            break

if __name__ == "__main__":
    start_app()