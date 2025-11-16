from sqlalchemy import create_engine, Column, Integer, String,Float
from sqlalchemy.orm import declarative_base, sessionmaker

# اتصال به دیتابیس SQLite
engine = create_engine("sqlite:///students.db", echo=True)
Base = declarative_base()

# تعریف مدل دانش‌آموز
class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    grades = Column(String)  # نمرات به صورت رشته‌ای، مثلاً "18,19,20"
    average = Column(Float, default=0)  # میانگین نمرات

# ساخت جدول‌ها (اگه هنوز ساخته نشده باشن)
Base.metadata.create_all(engine)

# ساخت سشن برای ارتباط با دیتابیس
SessionLocal = sessionmaker(bind=engine)
session = SessionLocal()
