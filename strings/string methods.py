text=" saanidhya sharma is good"
print(text.upper())
print(text.lower())
print(text.capitalize())
print(text.title())

print(text.strip())
print(text.lstrip())
print(text.rtrip())

print(text.find("is"))
print(text.replace("good","adorable"))

text="porsche,bmw,lamborghini"
cars=text.split(",")
print(cars)

new_text="?".join(cars)
print(new_text)

text="chiku420"
print(text.isalpha())
print(text.isdigit())
print(text.isalnum())
print(text.isspace())
