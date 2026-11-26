day      = input("What day is it? (Monday to Sanday): ").strip().capitalize()
weather  = input("What is the weather? (sunny / rainy / cloudy): ").strip().lower()
homework  = input("Is your homework done? (yes / no): ").strip().lower()

print(f"=== Your Plan for {day} ===")
print("-" * 35)


if weather == "sunny" and homework == "yes":
    print("After school: Head to the park - great weather and homework is done")


if weather == "rainy" or weather == "cloudy":
    print("Weather tip: Pack your umbrella - it may get wet outside")


if not (homework == "yes"):
    print("Homework    : Not done yet.Finish it before going out!")