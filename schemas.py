from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    is_admin: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    is_admin: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Stocks(BaseModel):
    symbol: Optional[str]=None
    exchange: Optional[str]=None
    company_name: Optional[str]=None
    market_cap: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadStocks(BaseModel):
    symbol: Optional[str]=None
    exchange: Optional[str]=None
    company_name: Optional[str]=None
    market_cap: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AiSignals(BaseModel):
    stock_id: Optional[int]=None
    signal_type: Optional[str]=None
    confidence_score: Optional[int]=None
    trigger_price: Optional[float]=None
    generated_at_dt: Optional[Any]=None


class ReadAiSignals(BaseModel):
    stock_id: Optional[int]=None
    signal_type: Optional[str]=None
    confidence_score: Optional[int]=None
    trigger_price: Optional[float]=None
    generated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SavedScreeners(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    criteria_string: Optional[str]=None
    alert_frequency: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadSavedScreeners(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    criteria_string: Optional[str]=None
    alert_frequency: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserWatchlists(BaseModel):
    user_id: int
    stock_id: int
    created_at_dt: Optional[Any]=None


class ReadUserWatchlists(BaseModel):
    user_id: int
    stock_id: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostAiSignals(BaseModel):
    stock_id: Optional[int]=None
    signal_type: Optional[str]=None
    confidence_score: Optional[int]=None
    trigger_price: Optional[Any]=None
    generated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSavedScreenersId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    name: Optional[str]=None
    criteria_string: Optional[str]=None
    alert_frequency: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserWatchlistsUserId(BaseModel):
    user_id: int = Field(...)
    stock_id: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutStocksId(BaseModel):
    id: int = Field(...)
    symbol: Optional[str]=None
    exchange: Optional[str]=None
    company_name: Optional[str]=None
    market_cap: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAiSignalsId(BaseModel):
    id: int = Field(...)
    stock_id: Optional[int]=None
    signal_type: Optional[str]=None
    confidence_score: Optional[int]=None
    trigger_price: Optional[Any]=None
    generated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserWatchlists(BaseModel):
    user_id: int = Field(...)
    stock_id: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    is_admin: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    is_admin: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSavedScreeners(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    criteria_string: Optional[str]=None
    alert_frequency: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostStocks(BaseModel):
    symbol: Optional[str]=None
    exchange: Optional[str]=None
    company_name: Optional[str]=None
    market_cap: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserWatchlistsUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_watchlists_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetAiSignalsIdQueryParams(BaseModel):
    """Query parameter validation for get_ai_signals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSavedScreenersIdQueryParams(BaseModel):
    """Query parameter validation for get_saved_screeners_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserWatchlistsUserIdQueryParams(BaseModel):
    """Query parameter validation for get_user_watchlists_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetStocksIdQueryParams(BaseModel):
    """Query parameter validation for get_stocks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSavedScreenersIdQueryParams(BaseModel):
    """Query parameter validation for delete_saved_screeners_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStocksIdQueryParams(BaseModel):
    """Query parameter validation for delete_stocks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAiSignalsIdQueryParams(BaseModel):
    """Query parameter validation for delete_ai_signals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
