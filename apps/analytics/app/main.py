from fastapi import FastAPI
from pydantic import BaseModel, Field
from datetime import date
app=FastAPI(title="PeopleCore Workforce Analytics",version="1.0.0")
class WorkforceSnapshot(BaseModel):
    active_employees:int=Field(ge=0)
    present_today:int=Field(ge=0)
    pending_leaves:int=Field(ge=0)
@app.get("/health")
def health(): return {"status":"ok","service":"peoplecore-analytics"}
@app.get("/analytics/workforce")
def workforce():
    # Synthetic demo values; replace with authorized, aggregated API input for real deployments.
    active,present,pending=6,5,1
    return {"attendanceRate":round(present/max(active,1)*100),"leaveUtilization":32,"headcount":active,"asOf":date.today().isoformat()}
@app.post("/analytics/workforce")
def calculate(snapshot:WorkforceSnapshot):
    return {"attendanceRate":round(snapshot.present_today/max(snapshot.active_employees,1)*100,1),"pendingLeaves":snapshot.pending_leaves,"headcount":snapshot.active_employees}
