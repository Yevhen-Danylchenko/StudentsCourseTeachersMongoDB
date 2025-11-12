from pymongo.collection import Collection

from Models.Teachers import Teachers

class Courses:
    def __init__(self, title, description, teacher: list):
        self.__title = title
        self.__description = description
        self.__teacher = teacher

    def to_dict(self):
        return {
            "title": self.__title,
            "description": self.__description,
            "teacher": self.__teacher.to_dict()
        }

    def save(self, collection: Collection):
        collection.insert_one(self.to_dict())

    @staticmethod
    def from_dict(info):
        from Models.Teachers import Teachers
        teacher_data = info.get("teacher", {})
        teacher_obj = Teachers.from_dict(teacher_data)
        return Courses(
            title=info.get("title"),
            description=info.get("description"),
            teacher=teacher_obj
        )
