from faker import Faker
import random
import string
import datetime
from datetime import date, datetime, timedelta

def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string

def generate_name():
    return generate_random_string(10)

def generate_login():
    return generate_random_string(10)

def generate_password():
    return Faker().password()

def generate_phone():
    return "+7999" + "".join(str(random.randint(0, 9)) for _ in range(7) )

def get_future_date(days_diff):
    return (date.today() + timedelta(days=days_diff)).strftime("%Y.%m.%d")

def get_date(full_datedata_str):
    d =  datetime.fromisoformat(full_datedata_str)
    dt_local = d.astimezone()
    return dt_local.strftime("%Y.%m.%d")
