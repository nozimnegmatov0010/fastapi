from pydantic import BaseModel, Field,field_validator

class DepartmentCreate(BaseModel):
    name:str=Field(max_length=100,min_length=3)
    floor:int=Field(ge=1)
    budget:float=Field(ge=0)

    @field_validator('name')
    @classmethod
    def validate_title(cls, value):
        if not value.istitle():
            raise ValueError('The name start with big letter')
        return value


class DoctorCreate(BaseModel):
    full_name:str=Field(max_length=100,min_length=3)
    specialization:str
    salary:int=Field(gt=0)
    department_id:int

    @field_validator('full_name')
    @classmethod
    def validate_title(cls, value):
        if not value.istitle():
            raise ValueError('The name start with big letter')
        return value


class OperationCreate(BaseModel):
    name:str=Field(max_length=100,min_length=3)
    operation_date:str
    cost:int=Field(gt=0)
    doctor_id:int


# Respons

class DepartmentRespons(BaseModel):
    id:int
    name:str
    floor:int
    budget:float

    class Config:
        from_attributes= True


class DoctorRespons(BaseModel):
    full_name:str
    specialization:str
    salary:int
    department:DepartmentRespons

    class Config:
        from_attributes= True

class OperationRespons(BaseModel):
    name:str
    operation_date:str
    cost:int
    doctors:list[DoctorRespons]

    class Config:
        from_attributes= True






