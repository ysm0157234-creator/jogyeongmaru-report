from pathlib import Path
import csv
import io

from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.requests import Request
from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from .database import Base, engine, get_db
from .models import Company, Report
from .schemas import CompanyBase, CompanyOut, ReportCreate, ReportOut, ReportUpdate

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="조경마루 생산·판매 신고 API", version="1.0.0")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "templates")


@app.on_event("startup")
def startup_database():
    Base.metadata.create_all(bind=engine)

@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/api/reports", response_model=list[ReportOut])
def list_reports(
    search: str = Query(default=""),
    agency: str = Query(default=""),
    report_type: str = Query(default=""),
    status: str = Query(default=""),
    db: Session = Depends(get_db),
):
    stmt = select(Report).order_by(Report.id.desc())

    if search:
        keyword = f"%{search}%"
        stmt = stmt.where(
            or_(
                Report.item_name.ilike(keyword),
                Report.variety_name.ilike(keyword),
                Report.customer.ilike(keyword),
                Report.lot_no.ilike(keyword),
            )
        )
    if agency:
        stmt = stmt.where(Report.agency == agency)
    if report_type:
        stmt = stmt.where(Report.report_type == report_type)
    if status:
        stmt = stmt.where(Report.status == status)

    return list(db.scalars(stmt).all())

@app.get("/api/reports/{report_id}", response_model=ReportOut)
def get_report(report_id: int, db: Session = Depends(get_db)):
    report = db.get(Report, report_id)
    if not report:
        raise HTTPException(status_code=404, detail="신고 자료를 찾을 수 없습니다.")
    return report

@app.post("/api/reports", response_model=ReportOut, status_code=201)
def create_report(payload: ReportCreate, db: Session = Depends(get_db)):
    report = Report(**payload.model_dump())
    db.add(report)
    db.commit()
    db.refresh(report)
    return report

@app.put("/api/reports/{report_id}", response_model=ReportOut)
def update_report(report_id: int, payload: ReportUpdate, db: Session = Depends(get_db)):
    report = db.get(Report, report_id)
    if not report:
        raise HTTPException(status_code=404, detail="신고 자료를 찾을 수 없습니다.")

    for key, value in payload.model_dump().items():
        setattr(report, key, value)

    db.commit()
    db.refresh(report)
    return report

@app.delete("/api/reports/{report_id}", status_code=204)
def delete_report(report_id: int, db: Session = Depends(get_db)):
    report = db.get(Report, report_id)
    if not report:
        raise HTTPException(status_code=404, detail="신고 자료를 찾을 수 없습니다.")

    db.delete(report)
    db.commit()

@app.get("/api/dashboard")
def dashboard(db: Session = Depends(get_db)):
    reports = list(db.scalars(select(Report)).all())
    return {
        "total": len(reports),
        "draft": sum(1 for r in reports if r.status == "작성 중"),
        "pending": sum(1 for r in reports if r.status == "전송 대기"),
        "done": sum(1 for r in reports if r.status == "완료"),
    }

@app.get("/api/company", response_model=CompanyOut)
def get_company(db: Session = Depends(get_db)):
    company = db.get(Company, 1)
    if not company:
        company = Company(id=1)
        db.add(company)
        db.commit()
        db.refresh(company)
    return company

@app.put("/api/company", response_model=CompanyOut)
def update_company(payload: CompanyBase, db: Session = Depends(get_db)):
    company = db.get(Company, 1)
    if not company:
        company = Company(id=1)
        db.add(company)

    for key, value in payload.model_dump().items():
        setattr(company, key, value)

    db.commit()
    db.refresh(company)
    return company

@app.get("/api/reports.csv")
def export_reports_csv(db: Session = Depends(get_db)):
    reports = list(db.scalars(select(Report).order_by(Report.id.desc())).all())

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow([
        "신고일", "기관", "구분", "품목명", "품종명", "수량", "단위",
        "생산지/보관지", "로트번호", "거래처", "담당자", "상태", "비고"
    ])
    for r in reports:
        writer.writerow([
            r.report_date, r.agency, r.report_type, r.item_name, r.variety_name,
            r.quantity, r.unit, r.location, r.lot_no, r.customer,
            r.manager, r.status, r.memo
        ])

    csv_bytes = ("\ufeff" + output.getvalue()).encode("utf-8")
    return StreamingResponse(
        io.BytesIO(csv_bytes),
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": 'attachment; filename="jogyeongmaru_reports.csv"'},
    )
