from fastapi import HTTPException, FastAPI, Depends, Query
from database import Base, get_db, SessionLocal
from models import Doctor,Department,Operation
from schemas import DepartmentCreate, DoctorCreate, OperationCreate, DepartmentRespons,DoctorRespons,OperationRespons
from sqlalchemy.orm import joinedload, selectinload


app = FastAPI()


@app.post('/departments/')
def department_create(department:DepartmentCreate,db:SessionLocal=Depends(get_db)):
    new_department=Department(**department.model_dump())

    db.add(new_department)
    db.commit()
    db.refresh(new_department)

    return new_department


@app.get('/departments/')
def department_get(db:SessionLocal=Depends(get_db)):
    return db.query(Department).all()


@app.get('/departments/{department_id}')
def department_get(department_id:int,db:SessionLocal=Depends(get_db)):
    department=db.query(Department).filter(Department.id==department_id).first()
    if not department:
        raise HTTPException(404,'not found')
    return department
    


@app.put('/departments/{department_id}')
def department_update(department_id:int,depart:DepartmentCreate,db:SessionLocal=Depends(get_db)):
    department=db.query(Department).filter(Department.id==department_id).first()
    if not department:
        raise HTTPException(404,'not found')
    department.name=depart.name
    department.floor=depart.floor
    department.budget=depart.budget

    db.commit()
    db.refresh(department)
    return department

@app.delete("/departments/{department_id}")
def delete_department(department_id: int, db: SessionLocal = Depends(get_db)):
    department = db.query(Department).filter(Department.id == department_id).first()
    if not department:
        raise HTTPException(404,  "not found")
    db.delete(department)
    db.commit()







@app.post('/doctors/')
def doctor_create(doctor:DoctorCreate,db:SessionLocal=Depends(get_db)):
    new_doctor=Doctor(**doctor.model_dump())

    db.add(new_doctor)
    db.commit()
    db.refresh(new_doctor)

    return new_doctor


@app.get('/doctors/',response_model=list[DoctorRespons])
def doctors_get(db:SessionLocal=Depends(get_db  )):
    return db.query(Doctor).options(joinedload(Doctor.department)).all()


@app.get('/doctors/{doctor_id}',response_model=list[DoctorRespons])
def doctor_get(doctor_id:int,db:SessionLocal=Depends(get_db)):
    doctor=db.query(Doctor).filter(Doctor.id==doctor_id).first()
    if not doctor:
        raise HTTPException(404,'not found')
    return doctor
    


@app.put('/doctors/{doctor_id}')
def doctor_update(doctor_id:int,doct:DoctorCreate,db:SessionLocal=Depends(get_db)):
    doctor=db.query(Doctor).filter(Doctor.id==doctor_id).first()
    if not doctor:
        raise HTTPException(404,'not found')
    doctor.full_name=doct.full_name
    doctor.specialization=doct.specialization
    doctor.salary=doct.salary
    

    db.commit()
    db.refresh(doctor)
    return doctor

@app.delete("/doctors/{doctor_id}")
def delete_doctor(doctor_id: int, db: SessionLocal = Depends(get_db)):
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if not doctor:
        raise HTTPException(404,  "not found")
    db.delete(doctor)
    db.commit()







