from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    role: Optional[str]=None
    health_profile_json: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    role: Optional[str]=None
    health_profile_json: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    sku: Optional[str]=None
    name: Optional[str]=None
    price: Optional[float]=None
    stock_quantity: Optional[int]=None
    category: Optional[str]=None
    is_prescription_required: Optional[int]=None
    created_at: Optional[Any]=None


class ReadProducts(BaseModel):
    sku: Optional[str]=None
    name: Optional[str]=None
    price: Optional[float]=None
    stock_quantity: Optional[int]=None
    category: Optional[str]=None
    is_prescription_required: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ProductImages(BaseModel):
    product_id: Optional[int]=None
    image_url: Optional[str]=None
    is_primary: Optional[int]=None
    created_at: Optional[Any]=None


class ReadProductImages(BaseModel):
    product_id: Optional[int]=None
    image_url: Optional[str]=None
    is_primary: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Orders(BaseModel):
    user_id: Optional[int]=None
    total_amount: Optional[float]=None
    order_status: Optional[str]=None
    shipping_address_json: Optional[str]=None
    created_at: Optional[Any]=None


class ReadOrders(BaseModel):
    user_id: Optional[int]=None
    total_amount: Optional[float]=None
    order_status: Optional[str]=None
    shipping_address_json: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class OrderItems(BaseModel):
    order_id: Optional[int]=None
    product_id: Optional[int]=None
    quantity: Optional[int]=None
    unit_price: Optional[float]=None


class ReadOrderItems(BaseModel):
    order_id: Optional[int]=None
    product_id: Optional[int]=None
    quantity: Optional[int]=None
    unit_price: Optional[float]=None
    class Config:
        from_attributes = True


class SymptomMappings(BaseModel):
    symptom_cluster_name: Optional[str]=None
    keywords_json: Optional[str]=None
    priority_score: Optional[int]=None
    is_active: Optional[int]=None
    reviewed_by_user_id: Optional[int]=None
    created_at: Optional[Any]=None


class ReadSymptomMappings(BaseModel):
    symptom_cluster_name: Optional[str]=None
    keywords_json: Optional[str]=None
    priority_score: Optional[int]=None
    is_active: Optional[int]=None
    reviewed_by_user_id: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class RecommendationLinks(BaseModel):
    symptom_mapping_id: Optional[int]=None
    product_id: Optional[int]=None
    rank: Optional[int]=None
    reason_for_recommendation: Optional[str]=None


class ReadRecommendationLinks(BaseModel):
    symptom_mapping_id: Optional[int]=None
    product_id: Optional[int]=None
    rank: Optional[int]=None
    reason_for_recommendation: Optional[str]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    role: Optional[str]=None
    health_profile_json: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    role: Optional[str]=None
    health_profile_json: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostRecommendationLinks(BaseModel):
    symptom_mapping_id: Optional[int]=None
    product_id: Optional[int]=None
    rank: Optional[int]=None
    reason_for_recommendation: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecommendationLinksId(BaseModel):
    id: int = Field(...)
    symptom_mapping_id: Optional[int]=None
    product_id: Optional[int]=None
    rank: Optional[int]=None
    reason_for_recommendation: Optional[str]=None

    class Config:
        from_attributes = True



class PostProductImages(BaseModel):
    product_id: Optional[int]=None
    image_url: Optional[str]=None
    is_primary: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProducts(BaseModel):
    sku: Optional[str]=None
    name: Optional[str]=None
    price: Optional[Any]=None
    stock_quantity: Optional[int]=None
    category: Optional[str]=None
    is_prescription_required: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: int = Field(...)
    sku: Optional[str]=None
    name: Optional[str]=None
    price: Optional[Any]=None
    stock_quantity: Optional[int]=None
    category: Optional[str]=None
    is_prescription_required: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrderItems(BaseModel):
    order_id: Optional[int]=None
    product_id: Optional[int]=None
    quantity: Optional[int]=None
    unit_price: Optional[Any]=None

    class Config:
        from_attributes = True



class PostOrders(BaseModel):
    user_id: Optional[int]=None
    total_amount: Optional[Any]=None
    order_status: Optional[str]=None
    shipping_address_json: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    total_amount: Optional[Any]=None
    order_status: Optional[str]=None
    shipping_address_json: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostSymptomMappings(BaseModel):
    symptom_cluster_name: Optional[str]=None
    keywords_json: Optional[str]=None
    priority_score: Optional[int]=None
    is_active: Optional[int]=None
    reviewed_by_user_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutSymptomMappingsId(BaseModel):
    id: int = Field(...)
    symptom_cluster_name: Optional[str]=None
    keywords_json: Optional[str]=None
    priority_score: Optional[int]=None
    is_active: Optional[int]=None
    reviewed_by_user_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductImagesId(BaseModel):
    id: int = Field(...)
    product_id: Optional[int]=None
    image_url: Optional[str]=None
    is_primary: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrderItemsId(BaseModel):
    id: int = Field(...)
    order_id: Optional[int]=None
    product_id: Optional[int]=None
    quantity: Optional[int]=None
    unit_price: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecommendationLinksIdQueryParams(BaseModel):
    """Query parameter validation for delete_recommendation_links_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductImagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_product_images_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecommendationLinksIdQueryParams(BaseModel):
    """Query parameter validation for get_recommendation_links_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSymptomMappingsIdQueryParams(BaseModel):
    """Query parameter validation for get_symptom_mappings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSymptomMappingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_symptom_mappings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductImagesIdQueryParams(BaseModel):
    """Query parameter validation for get_product_images_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
