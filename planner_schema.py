from typing import Literal, Optional
from pydantic import  BaseModel, Field


class ComparisonPlan(BaseModel):
    operation: Literal[
        "missing_in_de",
        "missing_in_ds",
        "row_count_by_date",
        "sum_metric_by_date",
        "column_mismatch"
    ] = Field(..., description="Type the operation to Perform")

    left_view: Literal[
        "ds_sales_norm"
    ] = Field(...,description="Left table normalized view")

    right_view: Literal[
        "de_sales_norm"
    ] = Field(..., description="Right table normalized view")

    join_key: Literal[
        "order_id"
    ] = Field(..., description="Join Key")

    group_by: Optional[Literal["order_date", "region", "status", "category"]] = Field(
        default=None,
        description="Grouping column when needed"
    )

    metric_column: Optional[Literal["quantity", "unit_price", "total_price"]] = Field(
        default=None,
        description="Metric column for aggregate comparisons"
    )

    compare_columns: Optional[list[Literal[
        "customer_id",
        "product_id",
        "product_name",
        "category",
        "quantity",
        "unit_price",
        "total_price",
        "order_date",
        "status",
        "region"
    ]]] = Field(
        default=None,
        description="Columns to compare for mismatch checks"
    )

    filters: list[str] = Field(
        default_factory=list,
        description="Optional safe filters in plain text"
    )

    user_question: str = Field(
        ..., description="Original user request"
    )
