from pydantic import BaseModel, Field


class SQLRenderResult(BaseModel):
    sql_query: str = Field(..., description="Spark SQL query to execute")