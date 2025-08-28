#1 
name=input("what is your name?")
print(f"Hello {name}! nice to meet you!")
#2
age=input("How old are you?")
current_age=int(age)
#3
current_year= 2025
birth_year=current_year-current_age
#4
future_years=input("How many years into the future would u like to know your age?")
future_input=int(future_years)
#5
future_age=current_age+future_input
future_year=current_year+future_input
#6
hobby=input("What is your favorite hobby?")
#7
print(f"\n----Personal information details----")
print(f"Name: {name}")
print(f"Current age: {current_age} years old")
print(f"Birth year: {birth_year}")
print(f"In {future_input}years ({future_year}), you will be {future_age}years old")
print(f"Favotite hobby: {hobby}")
#8
days_old=current_age*365
print(f"you are approx {days_old} days old")

