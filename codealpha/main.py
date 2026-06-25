import firebase_admin
from firebase_admin import credentials, db

# Connect Firebase
cred = credentials.Certificate("YOUR_JSON_FILE.json")

firebase_admin.initialize_app(cred, {
    'databaseURL': 'https://cloudredundancy-guard-default-rtdb.firebaseio.com/'
})

# Database reference
ref = db.reference("students")

# User input
name = input("Enter Name: ")
email = input("Enter Email: ").lower()
phone = input("Enter Phone: ")

# Get existing data
students = ref.get()

duplicate = False

# Check duplicates
if students:

    for key, value in students.items():

        if value['email'] == email:
            duplicate = True

        if value['phone'] == phone:
            duplicate = True

# Insert only unique data
if duplicate:
    print("Duplicate Data Found!")

else:

    new_student = {
        "name": name,
        "email": email,
        "phone": phone
    }

    ref.push(new_student)

    print("Unique Data Added Successfully")