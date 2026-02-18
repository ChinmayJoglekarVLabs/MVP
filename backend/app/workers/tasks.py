from datetime import datetime
import io
import pandas as pd
import duckdb
from sqlmodel import Session
from app.db.session import engine
from app.models.models import IngestionJob, Dataset, DatasetVersion, DatasetStatus
from app.services.storage import put_object
from app.workers.celery_app import celery


@celery.task(name="app.workers.tasks.process_ingestion")
def process_ingestion(job_id: int, filename: str, content: bytes):
    with Session(engine) as session:
        job = session.get(IngestionJob, job_id)
        dataset = session.get(Dataset, job.dataset_id)
        job.status = "running"
        dataset.status = DatasetStatus.ingesting
        job.logs += "Start ingestion\n"
        session.add(job)
        session.add(dataset)
        session.commit()

        if filename.endswith(".json"):
            df = pd.read_json(io.BytesIO(content))
        elif filename.endswith(".xlsx"):
            df = pd.read_excel(io.BytesIO(content))
        else:
            df = pd.read_csv(io.BytesIO(content))

        df = df.apply(lambda col: col.str.strip() if col.dtype == "object" else col)
        raw_key = f"raw/{dataset.id}/1/{filename}"
        put_object(raw_key, content)
        curated_path = f"/tmp/{dataset.id}_v1.parquet"
        duckdb.sql("SELECT * FROM df").to_parquet(curated_path)
        put_object(f"curated/{dataset.id}/1/data.parquet", open(curated_path, "rb").read())

        version = DatasetVersion(dataset_id=dataset.id, version=1, raw_path=raw_key, curated_path=f"curated/{dataset.id}/1/data.parquet", lineage="initial")
        dataset.schema_json = str({c: str(t) for c, t in df.dtypes.items()})
        dataset.status = DatasetStatus.ready
        job.status = "succeeded"
        job.updated_at = datetime.utcnow()
        job.logs += f"Rows: {len(df)}\n"
        session.add(version)
        session.add(dataset)
        session.add(job)
        session.commit()
