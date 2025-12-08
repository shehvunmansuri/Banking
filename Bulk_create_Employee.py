import json
import os
import django
import random       

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Bank.settings')
django.setup()

import json
from faker import Faker
from django.db import models 
from Banking.models import *


def main():

    fake = Faker()
    data=[]

    # for i in range(100):
    #     data.append({
    #         "name": fake.name(),
    #         "email": fake.unique.email(),
    #         "employee_id": fake.unique.bothify(text='EMP####'),
    #         "position": random.choice(["Manager", "Teller", "Loan Officer", "Customer Service"]),
    #         "phone_number": f''.join(filter(str.isdigit, fake.phone_number()))[:10],
    #         "address": fake.address(),
    #         "hire_date": fake.date_between(start_date='-5y', end_date='today').isoformat(),
    #     })

    #     with open('employee.json', "w") as f:
    #         json.dump(data, f, indent=4)

    #     print("EmPLOYEE JSON GENERATED!")

    branch = list(Branch.objects.all())
    with open("employee.json", "r") as f:
        data = json.load(f)     

    for item in data:
        common_branch = random.choice(branch)
        Employee.objects.create(
            name = item["name"],
            email = item["email"],
            employee_id = item["employee_id"],
            position = item["position"],
            branch = common_branch,
            phone_number = item["phone_number"],
            address = item["address"],
            hire_date = item["hire_date"],
        )
    print("✅ Data inserted successfully!")


if __name__ == "__main__":
    main()