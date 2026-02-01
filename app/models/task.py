from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.db.base import Base


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, nullable=False)
    status = Column(String, nullable=False, default="todo")

    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)

    program_id = Column(Integer, ForeignKey("programs.id"), nullable=True, index=True)

   
    owner = relationship("User", backref="tasks")
    program = relationship("Program", backref="tasks")
