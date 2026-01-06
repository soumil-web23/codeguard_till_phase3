import asyncio
from sqlalchemy import select
from new_project.db.session import async_session_maker
from new_project.db.models.job import Job

async def check_jobs():
    async with async_session_maker() as session:
        result = await session.execute(select(Job))
        jobs = result.scalars().all()
        
        print(f"Found {len(jobs)} jobs:")
        for job in jobs:
            print(f"ID: {job.id} | Status: {job.status} | Created: {job.created_at}")

if __name__ == "__main__":
    asyncio.run(check_jobs())
