import boto3
from botocore.client import Config
from app.core.config import settings


s3 = boto3.client(
    "s3",
    endpoint_url=f"http://{settings.minio_endpoint}",
    aws_access_key_id=settings.minio_access_key,
    aws_secret_access_key=settings.minio_secret_key,
    config=Config(signature_version="s3v4"),
    region_name="us-east-1",
)


def ensure_bucket():
    buckets = [b["Name"] for b in s3.list_buckets().get("Buckets", [])]
    if settings.minio_bucket not in buckets:
        s3.create_bucket(Bucket=settings.minio_bucket)


def put_object(key: str, content: bytes):
    ensure_bucket()
    s3.put_object(Bucket=settings.minio_bucket, Key=key, Body=content)


def presigned_put(key: str) -> str:
    ensure_bucket()
    return s3.generate_presigned_url(
        ClientMethod="put_object",
        Params={"Bucket": settings.minio_bucket, "Key": key},
        ExpiresIn=3600,
    )
