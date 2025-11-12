from pymongo.collection import Collection

class Students:
    def __init__(self, name, email, grades, courses: list):
        self.__name = name
        self.__email = email
        self.__grades = grades
        self.__courses = courses

    def to_dict(self):
        return {
           "name": self.__name,
            "email": self.__email,
            "grades": self.__grades,
            "courses": [course.to_dict() for course in self.__courses]
        }

    def save(self, collection: Collection):
        collection.insert_one(self.to_dict())

    @staticmethod
    def from_dict(info):
        from Models.Courses import Courses
        course_dicts = info.get("courses", [])
        course_objects = [Courses.from_dict(c) for c in course_dicts]
        return Students(
            name=info.get("name"),
            email=info.get("email"),
            grades=info.get("grades"),
            courses=course_objects
        )

