from models.student import Student

# undergraduate inherits all traits from the base student class
class Undergraduate(Student):
    def __init__(self, name, student_id, course, year):
        super().__init__(name, student_id, course)
        self.year = year

    def show_info(self):
        # grabs basic info and adds the year to the end
        basic_info = super().show_info()
        return "{}, year: {}".format(basic_info, self.year)