from exceptions import InvalidIDError

class Student:
    def __init__(self, name, student_id, course):
        self.name = name
        # underscore hides the id to show encapsulation
        self._student_id = student_id 
        self.course = course

    # getter safely returns the hidden id
    def get_student_id(self):
        return self._student_id

    # setter checks if the new id is numeric before saving
    def set_student_id(self, new_id):
        if not str(new_id).isdigit():
            raise InvalidIDError("id must be numeric.")
        self._student_id = new_id

    def show_info(self):
        return "name: {}, id: {}, course: {}".format(self.name, self._student_id, self.course)