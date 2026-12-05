from pydantic import BaseModel, ValidationError

class User(BaseModel):
    id: int
    name: str
    is_active: bool = True

try:
    user = User(id=101, name="siddhesh")
    print(user)

except ValidationError as e:
    print(e)