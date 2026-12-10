from pydantic import BaseModel, ConfigDict

class EmployeeCreate(BaseModel):
    FirstName: str
    Email: str
    Salary: float


class EmployeeResponse(BaseModel):
    EmployeeID: int
    FirstName: str
    Email: str
    Salary: float

    model_config = ConfigDict(from_attributes=True)