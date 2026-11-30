from pydantic import BaseModel, field_validator
from typing import Optional, List, Dict, Any
import math


class GroundwaterDataSchema(BaseModel):
    state: str
    district: str
    rainfall_mm: Optional[float] = None
    ground_water_recharge: Optional[float] = None
    gw_extraction: Optional[float] = None
    stage_of_gw_extraction: Optional[float] = None
    net_gw_availability: Optional[float] = None
    annual_extractable_gw_resource: Optional[float] = None

    class Config:
        from_attributes = True


class ChatMessage(BaseModel):
    message: str
    language: str = "en"
    session_id: Optional[str] = None
    context: Optional[Dict[str, Any]] = None


class ChatResponse(BaseModel):
    response: str
    data: Optional[List[dict]] = None
    suggestions: Optional[List[str]] = None
    chart_data: Optional[Dict[str, Any]] = None
    context: Optional[Dict[str, Any]] = None
    verified: Optional[bool] = None
    verification_issues: Optional[List[str]] = None
    scope_status: Optional[str] = None
    out_of_scope_reason: Optional[str] = None
    assessment_year: Optional[str] = None
    data_source: Optional[str] = None
    data_confidence: Optional[str] = None
    cgwb_category: Optional[str] = None
    cgwb_color: Optional[str] = None


class WhatIfRequest(BaseModel):
    state: str
    district: str
    pct_change: float

    @field_validator("state", "district")
    @classmethod
    def _non_empty_location(cls, v: str) -> str:
        cleaned = (v or "").strip()
        if not cleaned:
            raise ValueError("State and district must be non-empty")
        return cleaned

    @field_validator("pct_change")
    @classmethod
    def _valid_pct_change(cls, v: float) -> float:
        if not math.isfinite(v):
            raise ValueError("pct_change must be a finite number")
        if v < -100.0 or v > 1000.0:
            raise ValueError("pct_change must be between -100 and 1000")
        return v


class WhatIfResponse(BaseModel):
    response: str
    result: Dict[str, Any]
    chart_data: Optional[Dict[str, Any]] = None
    assessment_year: Optional[str] = None
    data_source: Optional[str] = None
    district: Optional[str] = None
    state: Optional[str] = None
