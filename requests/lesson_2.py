from pydantic import BaseModel
from typing import Optional
from typing import List
from pydantic import TypeAdapter





class User(BaseModel):
    name: str
    age: Optional[int] = None

json_data = {"name": "Alex", "age": 41}

validate_user = User(**json_data)



## Вложенные модели




class Address(BaseModel):
    city: str
    zip_code: str

class User(BaseModel):
    name: str
    age: int
    address: Address  # Вложенная модель

data = {
    "name": "Alex",
    "age": 41,
    "address": {
        "city": "Stavropol",
        "zip_code": "33-777"
    }
}

user = User(**data)

print(user.address.city)



## Валидация списков с TypeAdapter и перебором items


class User(BaseModel):
    name: str
    age: int

class UserList(BaseModel):
    users: List[User]

data = {
    "users": [
        {"name": "Alex", "age": 41},
        {"name": "Yuliana", "age": 40}
    ]
}

users = UserList(**data)
print(users.users[0].name)




## Либо не оборачивая список в BaseModel через TypeAdapter


class User(BaseModel):
    name: str
    age: int

adapter = TypeAdapter(list[User])

users = [
    {"name": "Alex", "age": 41},
    {"name": "Yuliana", "age": 40}
]

validated_users = adapter.validate_python(users)
print(validated_users[0].name)  # Alex