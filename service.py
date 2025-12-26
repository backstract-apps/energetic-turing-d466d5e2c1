from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_ai_signals(db: Session, raw_data: schemas.PostAiSignals):
    stock_id: int = raw_data.stock_id
    signal_type: str = raw_data.signal_type
    confidence_score: int = raw_data.confidence_score
    trigger_price: float = raw_data.trigger_price
    generated_at_dt: str = convert_to_datetime(raw_data.generated_at_dt)

    record_to_be_added = {
        "stock_id": stock_id,
        "signal_type": signal_type,
        "trigger_price": trigger_price,
        "generated_at_dt": generated_at_dt,
        "confidence_score": confidence_score,
    }
    new_ai_signals = models.AiSignals(**record_to_be_added)
    db.add(new_ai_signals)
    db.commit()
    # db.refresh(new_ai_signals)
    ai_signals_inserted_record = new_ai_signals.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_signals_inserted_record": ai_signals_inserted_record},
    }
    return res


async def put_saved_screeners_id(db: Session, raw_data: schemas.PutSavedScreenersId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    criteria_string: str = raw_data.criteria_string
    alert_frequency: str = raw_data.alert_frequency
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.SavedScreeners)
    query = query.filter(and_(models.SavedScreeners.id == id))
    saved_screeners_edited_record = query.first()

    if saved_screeners_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "alert_frequency": alert_frequency,
            "criteria_string": criteria_string,
        }.items():
            setattr(saved_screeners_edited_record, key, value)

        db.commit()

        # db.refresh(saved_screeners_edited_record)

        saved_screeners_edited_record = (
            saved_screeners_edited_record.to_dict()
            if hasattr(saved_screeners_edited_record, "to_dict")
            else vars(saved_screeners_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_screeners_edited_record": saved_screeners_edited_record},
    }
    return res


async def put_user_watchlists_user_id(
    db: Session, raw_data: schemas.PutUserWatchlistsUserId
):
    user_id: int = raw_data.user_id
    stock_id: int = raw_data.stock_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.UserWatchlists)
    query = query.filter(and_(models.UserWatchlists.user_id == user_id))
    user_watchlists_edited_record = query.first()

    if user_watchlists_edited_record:
        for key, value in {
            "user_id": user_id,
            "stock_id": stock_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(user_watchlists_edited_record, key, value)

        db.commit()

        # db.refresh(user_watchlists_edited_record)

        user_watchlists_edited_record = (
            user_watchlists_edited_record.to_dict()
            if hasattr(user_watchlists_edited_record, "to_dict")
            else vars(user_watchlists_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_watchlists_edited_record": user_watchlists_edited_record},
    }
    return res


async def delete_user_watchlists_user_id(db: Session, user_id: int):

    query = db.query(models.UserWatchlists)
    query = query.filter(and_(models.UserWatchlists.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_watchlists_deleted = record_to_delete.to_dict()
    else:
        user_watchlists_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_watchlists_deleted": user_watchlists_deleted},
    }
    return res


async def put_stocks_id(db: Session, raw_data: schemas.PutStocksId):
    id: int = raw_data.id
    symbol: str = raw_data.symbol
    exchange: str = raw_data.exchange
    company_name: str = raw_data.company_name
    market_cap: float = raw_data.market_cap
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Stocks)
    query = query.filter(and_(models.Stocks.id == id))
    stocks_edited_record = query.first()

    if stocks_edited_record:
        for key, value in {
            "id": id,
            "symbol": symbol,
            "exchange": exchange,
            "market_cap": market_cap,
            "company_name": company_name,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(stocks_edited_record, key, value)

        db.commit()

        # db.refresh(stocks_edited_record)

        stocks_edited_record = (
            stocks_edited_record.to_dict()
            if hasattr(stocks_edited_record, "to_dict")
            else vars(stocks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"stocks_edited_record": stocks_edited_record},
    }
    return res


async def get_user_watchlists(db: Session):

    query = db.query(models.UserWatchlists)

    user_watchlists_all = query.all()
    user_watchlists_all = (
        [new_data.to_dict() for new_data in user_watchlists_all]
        if user_watchlists_all
        else user_watchlists_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_watchlists_all": user_watchlists_all},
    }
    return res


async def get_ai_signals(db: Session):

    query = db.query(models.AiSignals)

    ai_signals_all = query.all()
    ai_signals_all = (
        [new_data.to_dict() for new_data in ai_signals_all]
        if ai_signals_all
        else ai_signals_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_signals_all": ai_signals_all},
    }
    return res


async def get_ai_signals_id(db: Session, id: int):

    query = db.query(models.AiSignals)
    query = query.filter(and_(models.AiSignals.id == id))

    ai_signals_one = query.first()

    ai_signals_one = (
        (
            ai_signals_one.to_dict()
            if hasattr(ai_signals_one, "to_dict")
            else vars(ai_signals_one)
        )
        if ai_signals_one
        else ai_signals_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_signals_one": ai_signals_one},
    }
    return res


async def put_ai_signals_id(db: Session, raw_data: schemas.PutAiSignalsId):
    id: int = raw_data.id
    stock_id: int = raw_data.stock_id
    signal_type: str = raw_data.signal_type
    confidence_score: int = raw_data.confidence_score
    trigger_price: float = raw_data.trigger_price
    generated_at_dt: str = convert_to_datetime(raw_data.generated_at_dt)

    query = db.query(models.AiSignals)
    query = query.filter(and_(models.AiSignals.id == id))
    ai_signals_edited_record = query.first()

    if ai_signals_edited_record:
        for key, value in {
            "id": id,
            "stock_id": stock_id,
            "signal_type": signal_type,
            "trigger_price": trigger_price,
            "generated_at_dt": generated_at_dt,
            "confidence_score": confidence_score,
        }.items():
            setattr(ai_signals_edited_record, key, value)

        db.commit()

        # db.refresh(ai_signals_edited_record)

        ai_signals_edited_record = (
            ai_signals_edited_record.to_dict()
            if hasattr(ai_signals_edited_record, "to_dict")
            else vars(ai_signals_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_signals_edited_record": ai_signals_edited_record},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_saved_screeners_id(db: Session, id: int):

    query = db.query(models.SavedScreeners)
    query = query.filter(and_(models.SavedScreeners.id == id))

    saved_screeners_one = query.first()

    saved_screeners_one = (
        (
            saved_screeners_one.to_dict()
            if hasattr(saved_screeners_one, "to_dict")
            else vars(saved_screeners_one)
        )
        if saved_screeners_one
        else saved_screeners_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_screeners_one": saved_screeners_one},
    }
    return res


async def get_stocks(db: Session):

    query = db.query(models.Stocks)

    stocks_all = query.all()
    stocks_all = (
        [new_data.to_dict() for new_data in stocks_all] if stocks_all else stocks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"stocks_all": stocks_all},
    }
    return res


async def get_saved_screeners(db: Session):

    query = db.query(models.SavedScreeners)

    saved_screeners_all = query.all()
    saved_screeners_all = (
        [new_data.to_dict() for new_data in saved_screeners_all]
        if saved_screeners_all
        else saved_screeners_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_screeners_all": saved_screeners_all},
    }
    return res


async def get_user_watchlists_user_id(db: Session, user_id: int):

    query = db.query(models.UserWatchlists)
    query = query.filter(and_(models.UserWatchlists.user_id == user_id))

    user_watchlists_one = query.first()

    user_watchlists_one = (
        (
            user_watchlists_one.to_dict()
            if hasattr(user_watchlists_one, "to_dict")
            else vars(user_watchlists_one)
        )
        if user_watchlists_one
        else user_watchlists_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_watchlists_one": user_watchlists_one},
    }
    return res


async def get_stocks_id(db: Session, id: int):

    query = db.query(models.Stocks)
    query = query.filter(and_(models.Stocks.id == id))

    stocks_one = query.first()

    stocks_one = (
        (stocks_one.to_dict() if hasattr(stocks_one, "to_dict") else vars(stocks_one))
        if stocks_one
        else stocks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"stocks_one": stocks_one},
    }
    return res


async def post_user_watchlists(db: Session, raw_data: schemas.PostUserWatchlists):
    user_id: int = raw_data.user_id
    stock_id: int = raw_data.stock_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "stock_id": stock_id,
        "created_at_dt": created_at_dt,
    }
    new_user_watchlists = models.UserWatchlists(**record_to_be_added)
    db.add(new_user_watchlists)
    db.commit()
    # db.refresh(new_user_watchlists)
    user_watchlists_inserted_record = new_user_watchlists.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_watchlists_inserted_record": user_watchlists_inserted_record},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    is_admin: int = raw_data.is_admin
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "is_admin": is_admin,
        "first_name": first_name,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    is_admin: int = raw_data.is_admin
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "is_admin": is_admin,
            "first_name": first_name,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_saved_screeners(db: Session, raw_data: schemas.PostSavedScreeners):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    criteria_string: str = raw_data.criteria_string
    alert_frequency: str = raw_data.alert_frequency
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "alert_frequency": alert_frequency,
        "criteria_string": criteria_string,
    }
    new_saved_screeners = models.SavedScreeners(**record_to_be_added)
    db.add(new_saved_screeners)
    db.commit()
    # db.refresh(new_saved_screeners)
    saved_screeners_inserted_record = new_saved_screeners.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_screeners_inserted_record": saved_screeners_inserted_record},
    }
    return res


async def post_stocks(db: Session, raw_data: schemas.PostStocks):
    symbol: str = raw_data.symbol
    exchange: str = raw_data.exchange
    company_name: str = raw_data.company_name
    market_cap: float = raw_data.market_cap
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "symbol": symbol,
        "exchange": exchange,
        "market_cap": market_cap,
        "company_name": company_name,
        "created_at_dt": created_at_dt,
    }
    new_stocks = models.Stocks(**record_to_be_added)
    db.add(new_stocks)
    db.commit()
    # db.refresh(new_stocks)
    stocks_inserted_record = new_stocks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"stocks_inserted_record": stocks_inserted_record},
    }
    return res


async def delete_saved_screeners_id(db: Session, id: int):

    query = db.query(models.SavedScreeners)
    query = query.filter(and_(models.SavedScreeners.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        saved_screeners_deleted = record_to_delete.to_dict()
    else:
        saved_screeners_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_screeners_deleted": saved_screeners_deleted},
    }
    return res


async def delete_stocks_id(db: Session, id: int):

    query = db.query(models.Stocks)
    query = query.filter(and_(models.Stocks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        stocks_deleted = record_to_delete.to_dict()
    else:
        stocks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"stocks_deleted": stocks_deleted},
    }
    return res


async def delete_ai_signals_id(db: Session, id: int):

    query = db.query(models.AiSignals)
    query = query.filter(and_(models.AiSignals.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        ai_signals_deleted = record_to_delete.to_dict()
    else:
        ai_signals_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_signals_deleted": ai_signals_deleted},
    }
    return res
