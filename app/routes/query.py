from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services import llm_engine, explanation, sql_validator
from app.services.schema_linker import get_schema_for_question
from app.db.connection import execute_sql
from app.utils.logger import get_logger

logger = get_logger(__name__)
router = APIRouter(prefix="/query")

class QueryRequest(BaseModel):
    question: str

class QueryResponse(BaseModel):
    sql: str
    explanation: str
    results: list

@router.post("/", response_model=QueryResponse)
def generate_sql_endpoint(request: QueryRequest):
    logger.info(f"User question: {request.question}")

    schema = get_schema_for_question(request.question)
    sql_query = llm_engine.generate_sql(request.question, schema)

    if not sql_validator.validate_sql(sql_query):
        logger.error("Unsafe SQL detected")
        raise HTTPException(status_code=400, detail="Unsafe SQL detected")

    explanation_text = explanation.explain_sql(request.question, sql_query)

    try:
        results = execute_sql(sql_query)
    except Exception as e:
        logger.exception("SQL execution failed")
        raise HTTPException(status_code=500, detail=str(e))

    return QueryResponse(
        sql=sql_query,
        explanation=explanation_text,
        results=results
    )
