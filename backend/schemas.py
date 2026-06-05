from pydantic import BaseModel
from datetime import date
from backend.enums import LeadStage


class CustomerCreate(BaseModel):
    name: str
    email: str
    company: str

class CustomerUpdate(BaseModel):
    name: str
    email: str
    company: str    

class UserCreate(BaseModel):
    full_name: str
    email: str
    password: str    

class UserLogin(BaseModel):
    email: str
    password: str    

class NoteCreate(BaseModel):
    content: str    


class NoteUpdate(BaseModel):
    content: str    

class TaskCreate(BaseModel):
    title: str
    description: str
    status: str
    priority: str
    due_date: date    

class TaskUpdate(BaseModel):
    title: str
    description: str
    status: str
    priority: str 
    due_date: date      

class LeadStageUpdate(BaseModel):
    lead_stage: LeadStage    