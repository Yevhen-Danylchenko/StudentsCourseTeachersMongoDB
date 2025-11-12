from pymongo import MongoClient
from pymongo import errors
from Models.Teachers import Teachers
from Models.Students import Students
from Models.Courses import Courses

# url = "mongodb+srv://yevhen_danylchenko_db_user:fgj783avQ9@testdb.9ovoox5.mongodb.net/?appName=testdb"
#
# client = MongoClient(url)
#
# try:
#     db = client.education_db
#     courses_collection = db.courses
#     teachers_collection = db.teachers
#     students_collection = db.students
# except errors.ServerSelectionTimeoutError:
#     print("Server unavailable")
#
# except Exception as e:
#     print(e)


teacher1 = Teachers("Олена Коваль", "koval@edu.ua", "Математика")
teacher2 = Teachers("Ігор Сидоренко", "sydorenko@edu.ua", "Інформатика")
teacher3 = Teachers("Марія Литвин", "lytvyn@edu.ua", "Фізика")

course1 = Courses("Алгебра", "Базовий курс алгебри", teacher1)
course2 = Courses("Програмування на Python", "Вступ до програмування", teacher2)
course3 = Courses("Фізика: механіка", "Основи механіки", teacher3)
course4 = Courses("Бази даних", "Реляційні та нереляційні БД", teacher2)
course5 = Courses("Геометрія", "Планіметрія та стереометрія", teacher1)

student1 = Students("Андрій Петренко", "andriy@edu.ua", 12,[course1, course2])
student2 = Students("Ірина Шевченко", "iryna@edu.ua", 10,[course3, course4])
student3 = Students("Олексій Бондар", "oleksiy@edu.ua", 11, [course2, course5])
student4 = Students("Наталія Гончар", "natalia@edu.ua", 12,[course1, course3, course4])
student5 = Students("Дмитро Кравченко", "dmytro@edu.ua", 9,[course5])

def AddObjects():
    # url = "mongodb+srv://yevhen_danylchenko_db_user:fgj783avQ9@testdb.9ovoox5.mongodb.net/?appName=testdb"

    client = MongoClient("mongodb+srv://yevhen_danylchenko_db_user:fgj783avQ9@testdb.9ovoox5.mongodb.net/?appName=testdb")
    try:
        db = client['education_db']
        courses_collection = db['courses']
        teachers_collection = db['teachers']
        students_collection = db['students']
    except errors.ServerSelectionTimeoutError:
        print("Server unavailable")

    except Exception as e:
        print(e)
    try:
        teachers_collection.insert_many([
            teacher1.to_dict(),
            teacher2.to_dict(),
            teacher3.to_dict()
        ])

        courses_collection.insert_many([
            course1.to_dict(),
            course2.to_dict(),
            course3.to_dict(),
            course4.to_dict(),
            course5.to_dict()
        ])

        students_collection.insert_many([
            student1.to_dict(),
            student2.to_dict(),
            student3.to_dict(),
            student4.to_dict(),
            student5.to_dict()
        ])

    except errors.ServerSelectionTimeoutError:
        print("Server unavailable")

    except Exception as e:
        print(e)