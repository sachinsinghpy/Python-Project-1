import datetime

name = input("What is your name :").strip()
while True:
    age = input("How old are you: ").strip()
    if age.isdigit():
        break
    else:
        print("Please enter a valid age (a number).")
city = input("Which city do you live in :").strip()
profession = input("What is your profession:").strip()
hobby = input("What is your favourite hobby:").strip()

intro_message = (
    f"Hello! my name is {name} , I'm {age} years old and live in {city}.\n"
    f"I work as a {profession} and I absolutely enjoy {hobby} in my free time.\n"
    f"Nice to meet you!\n" 
)

current_date = datetime.date.today().isoformat()
intro_message += f"\nLogged on: {current_date}"

border = "*" * 80

final_output = f"{border}\n {intro_message}\n{border}"

print(final_output)