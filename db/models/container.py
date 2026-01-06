from enum import Enum
from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
from new_project.db.session import Base
from new_project.db.models.job import Job

class ContainerStatus(str, Enum):
    STARTING = "STARTING"
    RUNNING = "RUNNING"
    EXITED = "EXITED"
    ORPHANED = "ORPHANED"

class JobContainer(Base):
    __tablename__ = "job_containers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    job_id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("jobs.id"))
    container_id: Mapped[str | None] = mapped_column(String, nullable=True) # Nullable until container starts
    tool: Mapped[str] = mapped_column(String)
    status: Mapped[ContainerStatus] = mapped_column(String, default=ContainerStatus.STARTING)
    exit_code: Mapped[int | None] = mapped_column(Integer, nullable=True)

    job = relationship("Job")
