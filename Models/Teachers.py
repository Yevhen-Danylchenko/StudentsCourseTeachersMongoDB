from pymongo.collection import Collection

class Teachers:
    def __init__(self, name, email, department):
        self.__name = name
        self.__email = email
        self.__department = department

    def to_dict(self):
        return {
            "name": self.__name,
            "email": self.__email,
            "department": self.__department
        }

    def save(self, collection: Collection):
        collection.insert_one(self.to_dict())

    @staticmethod
    def from_dict(info):
        return Teachers(
            name=info.get("name"),
            email=info.get("email"),
            department=info.get("department")
        )