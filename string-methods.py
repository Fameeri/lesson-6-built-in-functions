user_input = " Hello, world! "

print(f"original: '{user_input}'")
print(f"Stripped: '{user_input.strip()}'")
print(f"Lower: '{user_input.lower()}'")
print(f"Upper: '{user_input.upper()}'")
print(f"Title: '{user_input.title()}'")

clean_input = user_input.strip().title()
print(f"Cleaned: '{clean_input}'")

names = [" alice SMITH ", "BOB Jones", " Charlie Brown  "]
cleaned_names = []
for name in names:
    clean_name = name.strip().title()
    cleaned_names.append(clean_name)
print("Cleaned Names: ", cleaned_names)

sentence = "Python is amazing and Python is fun and Python is powerful"
print(f"Count of 'Python': {sentence.count('Python')}")
print(f"First 'is' at position: {sentence.find('is')}")
