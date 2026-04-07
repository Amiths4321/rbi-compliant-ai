from fastapi import FastAPI
from pydantic import BaseModel

from model import predict
from explain import explain_decision
from fairness import check_bias
from audit import log_decision

app = FastAPI()

class Request(BaseModel):
    income: float
    credit: float
    loan: float

@app.post("/loan")
def loan(req: Request):

    decision = predict([req.income, req.credit])

    reason = explain_decision(req.income, req.credit, req.loan)

    fairness = check_bias(req)

    result = {
        "approved": bool(decision),
        "risk_score": 100 - req.credit,
        "reason": reason,
        "fairness_check": fairness
    }

    log_decision(req.dict(), result)

    return result