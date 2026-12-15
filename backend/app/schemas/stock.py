from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class StockItemBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=120)
    category: str = Field(..., min_length=1, max_length=40)
    image_url: str = Field(..., min_length=1, max_length=255)
    current_quantity: float = Field(default=0.0, ge=0.0)
    par_level: float = Field(default=0.0, ge=0.0)
    unit: str = Field(..., min_length=1, max_length=30)


class StockItemCreate(StockItemBase):
    pass


class StockItemUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=120)
    category: str | None = Field(default=None, min_length=1, max_length=40)
    image_url: str | None = Field(default=None, min_length=1, max_length=255)
    current_quantity: float | None = Field(default=None, ge=0.0)
    par_level: float | None = Field(default=None, ge=0.0)
    unit: str | None = Field(default=None, min_length=1, max_length=30)


class StockItemRead(StockItemBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    last_updated: datetime


class StockLogBase(BaseModel):
    stock_item_id: int = Field(..., gt=0)
    change_amount: float = Field(...)
    reason: str = Field(..., min_length=1, max_length=80)


class StockLogCreate(StockLogBase):
    pass


class StockLogRead(StockLogBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime

class StockLevelUpdate(BaseModel):
    current_quantity: float = Field(..., ge=0.0)
    reason: str = Field(default="daily_check", min_length=1, max_length=80)    