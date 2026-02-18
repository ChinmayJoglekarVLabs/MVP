from sqlmodel import Session, select
from app.db.session import engine
from app.models.models import User, Dataset, Role, DatasetStatus
from app.core.security import hash_password


def run():
    with Session(engine) as s:
        seeds = [
            ("admin@openlake.local", "admin123", Role.admin),
            ("geek@openlake.local", "geek123", Role.datageek),
            ("analyst@openlake.local", "analyst123", Role.analyst),
        ]
        for email, pwd, role in seeds:
            if not s.exec(select(User).where(User.email == email)).first():
                s.add(User(email=email, hashed_password=hash_password(pwd), role=role, client_name="Acme", plan_tier="Pro"))
        s.commit()
        owner = s.exec(select(User).where(User.role == Role.datageek)).first()
        if owner and not s.exec(select(Dataset).where(Dataset.name == "Sample Sales")).first():
            s.add(Dataset(name="Sample Sales", description="Seed dataset", owner_id=owner.id, tags="sales,seed", source_type="query_output", status=DatasetStatus.ready, schema_json='{"region":"str","amount":"float"}'))
        s.commit()


if __name__ == "__main__":
    run()
