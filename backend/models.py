from sqlalchemy import Column, Integer, String
from pydantic import BaseModel, ConfigDict

from database import Base


class Employee(Base):
    __tablename__ = "employees"

    employee_number = Column(Integer, primary_key=True)

    age = Column(Integer, nullable=False)
    attrition = Column(String, nullable=False, index=True)
    business_travel = Column(String, nullable=False)
    daily_rate = Column(Integer, nullable=False)
    department = Column(String, nullable=False, index=True)
    distance_from_home = Column(Integer, nullable=False)
    education = Column(Integer, nullable=False)
    education_field = Column(String, nullable=False)
    employee_count = Column(Integer, nullable=False)
    environment_satisfaction = Column(Integer, nullable=False)
    gender = Column(String, nullable=False, index=True)
    hourly_rate = Column(Integer, nullable=False)
    job_involvement = Column(Integer, nullable=False)
    job_level = Column(Integer, nullable=False)
    job_role = Column(String, nullable=False, index=True)
    job_satisfaction = Column(Integer, nullable=False)
    marital_status = Column(String, nullable=False)
    monthly_income = Column(Integer, nullable=False)
    monthly_rate = Column(Integer, nullable=False)
    num_companies_worked = Column(Integer, nullable=False)
    over_18 = Column(String, nullable=False)
    over_time = Column(String, nullable=False, index=True)
    percent_salary_hike = Column(Integer, nullable=False)
    performance_rating = Column(Integer, nullable=False)
    relationship_satisfaction = Column(Integer, nullable=False)
    standard_hours = Column(Integer, nullable=False)
    stock_option_level = Column(Integer, nullable=False)
    total_working_years = Column(Integer, nullable=False)
    training_times_last_year = Column(Integer, nullable=False)
    work_life_balance = Column(Integer, nullable=False)
    years_at_company = Column(Integer, nullable=False)
    years_in_current_role = Column(Integer, nullable=False)
    years_since_last_promotion = Column(Integer, nullable=False)
    years_with_curr_manager = Column(Integer, nullable=False)


class EmployeeOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    employee_number: int
    age: int
    attrition: str
    business_travel: str
    daily_rate: int
    department: str
    distance_from_home: int
    education: int
    education_field: str
    employee_count: int
    environment_satisfaction: int
    gender: str
    hourly_rate: int
    job_involvement: int
    job_level: int
    job_role: str
    job_satisfaction: int
    marital_status: str
    monthly_income: int
    monthly_rate: int
    num_companies_worked: int
    over_18: str
    over_time: str
    percent_salary_hike: int
    performance_rating: int
    relationship_satisfaction: int
    standard_hours: int
    stock_option_level: int
    total_working_years: int
    training_times_last_year: int
    work_life_balance: int
    years_at_company: int
    years_in_current_role: int
    years_since_last_promotion: int
    years_with_curr_manager: int
