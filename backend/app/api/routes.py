from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlmodel import Session, select
from app.db.session import get_session
from app.models.models import User, Dataset, IngestionJob, Dashboard, Role
from app.schemas.schemas import (
    LoginRequest,
    Token,
    UserOut,
    DatasetCreate,
    DatasetOut,
    JobOut,
    AnalysisResult,
    InsightRequest,
    InsightResponse,
    DashboardCreate,
    DashboardOut,
)
from app.core.security import verify_password, create_access_token
from app.api.deps import get_current_user, require_roles
from app.workers.tasks import process_ingestion
from app.services.storage import presigned_put
from app.services.analytics import descriptive_stats, correlations, outliers_iqr, survey_summary
from app.services.insights import generate_insight
import pandas as pd

router = APIRouter(prefix="/api")


@router.post("/auth/login", response_model=Token)
def login(payload: LoginRequest, session: Session = Depends(get_session)):
    user = session.exec(select(User).where(User.email == payload.email)).first()
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return Token(access_token=create_access_token(user.email))


@router.get("/auth/me", response_model=UserOut)
def me(user: User = Depends(get_current_user)):
    return UserOut(id=user.id, email=user.email, role=user.role.value)


@router.post("/datasets", response_model=DatasetOut)
def create_dataset(payload: DatasetCreate, user: User = Depends(require_roles(Role.datageek, Role.admin)), session: Session = Depends(get_session)):
    dataset = Dataset(name=payload.name, description=payload.description, tags=payload.tags, source_type=payload.source_type, owner_id=user.id)
    session.add(dataset)
    session.commit()
    session.refresh(dataset)
    return dataset


@router.get("/datasets", response_model=list[DatasetOut])
def list_datasets(user: User = Depends(get_current_user), session: Session = Depends(get_session)):
    q = select(Dataset)
    if user.role == Role.analyst:
        q = q.where(Dataset.status == "Ready")
    return session.exec(q).all()


@router.post("/jobs/upload", response_model=JobOut)
def create_upload_job(dataset_id: int, file: UploadFile = File(...), user: User = Depends(require_roles(Role.datageek, Role.admin)), session: Session = Depends(get_session)):
    job = IngestionJob(dataset_id=dataset_id, connector_type="file_upload", status="queued")
    session.add(job)
    session.commit()
    session.refresh(job)
    content = file.file.read()
    process_ingestion.delay(job.id, file.filename, content)
    return job


@router.get("/jobs/{job_id}", response_model=JobOut)
def get_job(job_id: int, user: User = Depends(get_current_user), session: Session = Depends(get_session)):
    return session.get(IngestionJob, job_id)


@router.get("/ingest/presigned")
def get_presigned(dataset_id: int, filename: str, user: User = Depends(require_roles(Role.datageek, Role.admin))):
    return {"url": presigned_put(f"raw/{dataset_id}/1/{filename}")}


@router.get("/analytics/descriptive/{dataset_id}", response_model=AnalysisResult)
def analytics_descriptive(dataset_id: int, user: User = Depends(get_current_user)):
    df = pd.DataFrame({"a": [1, 2, 3], "b": [2, 3, 4]})
    return AnalysisResult(dataset_id=dataset_id, metric="descriptive", data=descriptive_stats(df))


@router.get("/analytics/correlation/{dataset_id}", response_model=AnalysisResult)
def analytics_corr(dataset_id: int, user: User = Depends(get_current_user)):
    df = pd.DataFrame({"a": [1, 2, 3], "b": [2, 3, 4]})
    return AnalysisResult(dataset_id=dataset_id, metric="correlation", data=correlations(df))


@router.get("/analytics/outliers/{dataset_id}", response_model=AnalysisResult)
def analytics_outliers(dataset_id: int, user: User = Depends(get_current_user)):
    df = pd.DataFrame({"a": [1, 2, 3, 100], "b": [2, 3, 4, 5]})
    return AnalysisResult(dataset_id=dataset_id, metric="outliers", data=outliers_iqr(df))


@router.get("/analytics/survey/{dataset_id}", response_model=AnalysisResult)
def analytics_survey(dataset_id: int, user: User = Depends(get_current_user)):
    df = pd.DataFrame({"q1": ["A", "B", "A"], "q2": [5, 4, 3], "q3": ["long text", "", "feedback"]})
    return AnalysisResult(dataset_id=dataset_id, metric="survey", data=survey_summary(df))


@router.post("/insights/generate", response_model=InsightResponse)
def create_insight(payload: InsightRequest, user: User = Depends(get_current_user)):
    return generate_insight(payload.analysis_summary)


@router.get("/insights/template/{dataset_id}", response_model=InsightResponse)
def template_insight(dataset_id: int, user: User = Depends(get_current_user)):
    return generate_insight(f"dataset {dataset_id}")


@router.post("/dashboards", response_model=DashboardOut)
def create_dashboard(payload: DashboardCreate, user: User = Depends(require_roles(Role.analyst, Role.admin)), session: Session = Depends(get_session)):
    dash = Dashboard(name=payload.name, config_json=payload.config_json, owner_id=user.id)
    session.add(dash)
    session.commit()
    session.refresh(dash)
    return dash


@router.get("/dashboards", response_model=list[DashboardOut])
def list_dashboards(user: User = Depends(get_current_user), session: Session = Depends(get_session)):
    return session.exec(select(Dashboard)).all()


@router.get("/admin/users", response_model=list[UserOut])
def list_users(user: User = Depends(require_roles(Role.admin)), session: Session = Depends(get_session)):
    users = session.exec(select(User)).all()
    return [UserOut(id=u.id, email=u.email, role=u.role.value) for u in users]
