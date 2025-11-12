from pymongo import MongoClient
from pymongo import errors
from Models.Teachers import Teachers
from Models.Students import Students
from Models.Courses import Courses
from AddingObjects import AddObjects

#fgj783avQ9

url = "mongodb+srv://yevhen_danylchenko_db_user:fgj783avQ9@testdb.9ovoox5.mongodb.net/?appName=testdb"
def menu():
    AddObjects()
    try:
        client = MongoClient(url)
        db = client['education_db']
        teachers = db['teachers']
        students = db['students']
        courses = db['courses']
    except errors.ConnectionFailure:
        print("Не вдалося підключитися до MongoDB Atlas.")
        return

    while True:
        print("\nМеню:")
        print("1. Додати студента")
        print("2. Переглянути всі курси")
        print("3. Знайти студентів курсу")
        print("4. Оновити дані викладача")
        print("5. Видалити курс")
        print("6. Показати статистику курсів")
        print("7. Порахувати кількість студентів")
        print("8. Вихід")

        choice = input("Виберіть опцію: ")

        if choice == "1":
            name = input("Ім'я студента: ")
            email = input("Email студента: ")
            grades = input("Оцінка студента: ")
            course_titles = input("Назви курсів через кому: ").split(",")
            enrolled = []
            for title in course_titles:
                course_doc = courses.find_one({"title": title.strip()})
                if course_doc:
                    enrolled.append(Courses.from_dict(course_doc))
            student = Students(name, email, grades, enrolled)
            student.save(students)
            print("Студента додано.")

        elif choice == "2":
            print("\nКурси:")
            for course in courses.find():
                print(f"- {course['title']} ({course['description']})")

        elif choice == "3":
            title = input("Назва курсу: ")
            print(f"\nСтуденти, що відвідують '{title}':")
            for student in students.find():
                for course in student.get("enrolled_courses", []):
                    if course.get("title") == title:
                        print(f"- {student['name']}")

        elif choice == "4":
            email = input("Email викладача для оновлення: ")
            new_name = input("Нове ім'я: ")
            new_department = input("Новий факультет: ")
            result = teachers.update_one(
                {"email": email},
                {"$set": {"name": new_name, "department": new_department}}
            )
            if result.modified_count:
                print("Дані викладача оновлено.")
            else:
                print("Викладача не знайдено.")

        elif choice == "5":
            title = input("Назва курсу для видалення: ")
            result = courses.delete_one({"title": title})
            if result.deleted_count:
                print("Курс видалено.")
            else:
                print("Курс не знайдено.")

        elif choice == "6":
            print("\nСтатистика курсів:")
            for course in courses.find():
                count = students.count_documents({
                    "courses.title": course["title"]
                })
                print(f"- {course['title']}: {count} студентів")

        elif choice == "7":
            total = students.count_documents({})
            print(f"\nЗагальна кількість студентів: {total}")

        elif choice == "8":
            print("До побачення!")
            break

        else:
            print("Невірний вибір. Спробуйте ще раз.")

if __name__ == "__main__":
    menu()