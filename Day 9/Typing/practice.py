from pydantic import BaseModel, EmailStr, Field

class Student(BaseModel):
    name: str = Field(min_length=3, max_length=30)
    age: float = Field(gt=18,description="Must be greater than Eighteen")
    contact_email: EmailStr


student_registration = Student(name="Siddhesh", age=19, contact_email="sidd@example.com")
print(student_registration)