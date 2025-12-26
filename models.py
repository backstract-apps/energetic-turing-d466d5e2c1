from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    first_name = Column(String, primary_key=False )
    is_admin = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Stocks(Base):
    __tablename__ = 'stocks'
    id = Column(Integer, primary_key=True, autoincrement=True )
    symbol = Column(String, primary_key=False )
    exchange = Column(String, primary_key=False )
    company_name = Column(String, primary_key=False )
    market_cap = Column(Float, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class AiSignals(Base):
    __tablename__ = 'ai_signals'
    id = Column(Integer, primary_key=True, autoincrement=True )
    stock_id = Column(Integer, primary_key=False )
    signal_type = Column(String, primary_key=False )
    confidence_score = Column(Integer, primary_key=False )
    trigger_price = Column(Float, primary_key=False )
    generated_at_dt = Column(DateTime, primary_key=False )


class SavedScreeners(Base):
    __tablename__ = 'saved_screeners'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    criteria_string = Column(String, primary_key=False )
    alert_frequency = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class UserWatchlists(Base):
    __tablename__ = 'user_watchlists'
    user_id = Column(Integer, primary_key=True )
    stock_id = Column(Integer, primary_key=True )
    created_at_dt = Column(DateTime, primary_key=False )


