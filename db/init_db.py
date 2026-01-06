import asyncio
from new_project.db.session import engine, Base
# Import models to register them with Base
from new_project.db.models.job import Job
from new_project.db.models.container import JobContainer

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all) # Optional: clear DB for dev
        await conn.run_sync(Base.metadata.create_all)
    print("Database initialized successfully.")

if __name__ == "__main__":
    asyncio.run(init_db())
