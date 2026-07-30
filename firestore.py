import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore

cred = credentials.Certificate(
    "C:\\Users\\BOSS DOGG\\OneDrive - BYU-Pathway Worldwide\\Desktop\\Cloud Database\\healthandfitness-b8c72-firebase-adminsdk-fbsvc-c622d97aff.json"
)



firebase_admin.initialize_app(cred)



db = firestore.client()





def add_daily_log(user_id):
    date = input("Enter date (YYYY-MM-DD): ")
    steps = int(input("Steps: "))
    calories = int(input("Calories Burned: "))
    water = int(input("Water Taken: "))
    sleep = float(input("Hours Slept: "))
    workouts = input("Workouts (comma seperated): ").split(",")

    db.collection("user").document(user_id).collection("daily_logs").document(date).set({
        "steps": steps,
        "calories": calories,
        "water": water,
        "sleep_hours": sleep,
        "workouts": workouts
    })
    print("Daily Log Added.")



def view_daily_log(user_id):
    date = input("Enter date to view (YYYY-MM-DD): ")
    doc = db.collection("users").document(user_id).collection("daily_logs").document(date).get()

    if doc.exist:
        print(doc.to_dict())
    else:
        print("No log found for that date. ")


def update_daily_log(user_id):
    date = input("Enter the date to update (YYYY-MM-DD):  ")
    field = input("Which field do you want to update? (steps/calories/water/sleep_hours/workouts: )")
    value = input("Enter new value: ")

    if field == "steps" or field == "calories" or field == "water":
        value = int(value)
    elif field == "sleep_hours":
        value = float(values)
    elif field == "workouts":
        value = value.split(",")

    db.collection("user").document(user_id).collection("daily_logs").document(date).update({
        field: value
    })

    print("Daily log update.")

def delete_daily_log(user_id):
    date = input("Enter date to delete (YYYY-MM-DD): ")
    db.collection("users").document(user_id).collection("daily_logs").document(date).delete()
    print("Daily log Deleted.")



    
def main():
    user_id = input("Enter your user ID: ")

    while True:
        print(". Select An Option: ")
        print("1. Add daily log")
        print("2. View daily log")
        print("3. Update daily log")
        print("4. Delete daily log")
        print("5. Exit")

        choice = input("Enter choice: ")
        if choice == "1":
            add_daily_log(user_id)
        elif choice == "2":
            view_daily_log(user_id)
        elif choice == "3":
            update_daily_log(user_id)
        elif choice == "4":
            delete_daily_log(user_id)
        elif choice == "5" :
            break
        else:
            print("Invalid Choice.")


main()
