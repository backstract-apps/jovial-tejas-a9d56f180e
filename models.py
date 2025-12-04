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
    role = Column(String, primary_key=False )
    health_profile_json = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Products(Base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True, autoincrement=True )
    sku = Column(String, primary_key=False )
    name = Column(String, primary_key=False )
    price = Column(Float, primary_key=False )
    stock_quantity = Column(Integer, primary_key=False )
    category = Column(String, primary_key=False )
    is_prescription_required = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class ProductImages(Base):
    __tablename__ = 'product_images'
    id = Column(Integer, primary_key=True, autoincrement=True )
    product_id = Column(Integer, primary_key=False )
    image_url = Column(String, primary_key=False )
    is_primary = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Orders(Base):
    __tablename__ = 'orders'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    total_amount = Column(Float, primary_key=False )
    order_status = Column(String, primary_key=False )
    shipping_address_json = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class OrderItems(Base):
    __tablename__ = 'order_items'
    id = Column(Integer, primary_key=True, autoincrement=True )
    order_id = Column(Integer, primary_key=False )
    product_id = Column(Integer, primary_key=False )
    quantity = Column(Integer, primary_key=False )
    unit_price = Column(Float, primary_key=False )


class SymptomMappings(Base):
    __tablename__ = 'symptom_mappings'
    id = Column(Integer, primary_key=True, autoincrement=True )
    symptom_cluster_name = Column(String, primary_key=False )
    keywords_json = Column(String, primary_key=False )
    priority_score = Column(Integer, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    reviewed_by_user_id = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class RecommendationLinks(Base):
    __tablename__ = 'recommendation_links'
    id = Column(Integer, primary_key=True, autoincrement=True )
    symptom_mapping_id = Column(Integer, primary_key=False )
    product_id = Column(Integer, primary_key=False )
    rank = Column(Integer, primary_key=False )
    reason_for_recommendation = Column(String, primary_key=False )


