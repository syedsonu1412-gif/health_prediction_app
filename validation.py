import re
from datetime import date

def validate_email(email):

    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    return re.match(pattern, email)

def validate_dob(dob):

    if dob > date.today():
        return False

    return True

def validate_numeric(value):

    try:
        float(value)
        return True

    except ValueError:
        return False