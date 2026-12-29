from pydantic import BaseModel, ValidationError

class Student(BaseModel):
  roll_number: int
  name: str
  brnach: str
  dob: str


try:
  a = Student(roll_number=123, name="John Doe", brnach="Computer Science", dob="2000-01-01")
  print(a)
except ValidationError as e:
  print(f"Error occurred: {e}")
