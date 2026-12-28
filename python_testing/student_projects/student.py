def create_students(name, age):
    if not name or name.strip() == "":
        raise ValueError("Student name is rquired")

    if age is None or not(5 <= age <=100):
        raise ValueError("Age must be between 5 and 100")

    return {"name": name.strip(), "age":age}

result = create_students("aman", 20)
print(result)