from fastapi import APIRouter, File, UploadFile, HTTPException, Depends, Form
from typing import List, Annotated
import uuid
import os
import aiofiles
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from new_project.db.session import get_db
from new_project.db.models.job import Job, JobStatus

router = APIRouter()

STORAGE_DIR = "storage"

@router.post("/scan")
async def scan_file(
    file: UploadFile = File(...),
    tools: Annotated[List[str], Form()] = ["trivy"], # Default
    db: AsyncSession = Depends(get_db)
):
    # Validate file extension
    if not file.filename.endswith(".zip"):
        raise HTTPException(status_code=400, detail="Only .zip files are allowed")

    # Generate Job ID
    job_id = uuid.uuid4()
    
    # Create storage directory
    job_storage_dir = os.path.join(STORAGE_DIR, str(job_id))
    os.makedirs(job_storage_dir, exist_ok=True)
    
    file_path = os.path.join(job_storage_dir, "source.zip")

    # Save file
    async with aiofiles.open(file_path, 'wb') as out_file:
        content = await file.read()
        await out_file.write(content)

    # Insert Job into DB
    new_job = Job(id=job_id, status=JobStatus.QUEUED)
    db.add(new_job)
    await db.commit()
    await db.refresh(new_job)

    return {"job_id": str(new_job.id), "status": new_job.status}

@router.get("/jobs/{job_id}")
async def get_job_status(job_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Job).filter(Job.id == job_id))
    job = result.scalars().first()
    
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
        
    return {
        "job_id": str(job.id),
        "status": job.status,
        "created_at": job.created_at,
        "result": job.result
    }
