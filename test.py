age = 30

def get_age_category(age):
    if age <= 12:
        return"child"
    elif age > 12 and age <= 20:
        return"teenager"
    elif age > 20 and age <= 40:
        return"young"
    elif age > 40 and age <= 60:
        return"adult"
    else:
        return"elder"

result = get_age_category(age)

print(result)