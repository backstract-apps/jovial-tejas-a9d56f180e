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
        return None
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


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    role: str = raw_data.role
    health_profile_json: str = raw_data.health_profile_json
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "created_at": created_at,
        "first_name": first_name,
        "password_hash": password_hash,
        "health_profile_json": health_profile_json,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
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
    role: str = raw_data.role
    health_profile_json: str = raw_data.health_profile_json
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "created_at": created_at,
            "first_name": first_name,
            "password_hash": password_hash,
            "health_profile_json": health_profile_json,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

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


async def get_symptom_mappings(db: Session):

    query = db.query(models.SymptomMappings)

    symptom_mappings_all = query.all()
    symptom_mappings_all = (
        [new_data.to_dict() for new_data in symptom_mappings_all]
        if symptom_mappings_all
        else symptom_mappings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"symptom_mappings_all": symptom_mappings_all},
    }
    return res


async def post_recommendation_links(
    db: Session, raw_data: schemas.PostRecommendationLinks
):
    symptom_mapping_id: int = raw_data.symptom_mapping_id
    product_id: int = raw_data.product_id
    rank: int = raw_data.rank
    reason_for_recommendation: str = raw_data.reason_for_recommendation

    record_to_be_added = {
        "rank": rank,
        "product_id": product_id,
        "symptom_mapping_id": symptom_mapping_id,
        "reason_for_recommendation": reason_for_recommendation,
    }
    new_recommendation_links = models.RecommendationLinks(**record_to_be_added)
    db.add(new_recommendation_links)
    db.commit()
    db.refresh(new_recommendation_links)
    recommendation_links_inserted_record = new_recommendation_links.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "recommendation_links_inserted_record": recommendation_links_inserted_record
        },
    }
    return res


async def put_recommendation_links_id(
    db: Session, raw_data: schemas.PutRecommendationLinksId
):
    id: int = raw_data.id
    symptom_mapping_id: int = raw_data.symptom_mapping_id
    product_id: int = raw_data.product_id
    rank: int = raw_data.rank
    reason_for_recommendation: str = raw_data.reason_for_recommendation

    query = db.query(models.RecommendationLinks)
    query = query.filter(and_(models.RecommendationLinks.id == id))
    recommendation_links_edited_record = query.first()

    if recommendation_links_edited_record:
        for key, value in {
            "id": id,
            "rank": rank,
            "product_id": product_id,
            "symptom_mapping_id": symptom_mapping_id,
            "reason_for_recommendation": reason_for_recommendation,
        }.items():
            setattr(recommendation_links_edited_record, key, value)

        db.commit()
        db.refresh(recommendation_links_edited_record)

        recommendation_links_edited_record = (
            recommendation_links_edited_record.to_dict()
            if hasattr(recommendation_links_edited_record, "to_dict")
            else vars(recommendation_links_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "recommendation_links_edited_record": recommendation_links_edited_record
        },
    }
    return res


async def delete_recommendation_links_id(db: Session, id: int):

    query = db.query(models.RecommendationLinks)
    query = query.filter(and_(models.RecommendationLinks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        recommendation_links_deleted = record_to_delete.to_dict()
    else:
        recommendation_links_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recommendation_links_deleted": recommendation_links_deleted},
    }
    return res


async def get_product_images(db: Session):

    query = db.query(models.ProductImages)

    product_images_all = query.all()
    product_images_all = (
        [new_data.to_dict() for new_data in product_images_all]
        if product_images_all
        else product_images_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_images_all": product_images_all},
    }
    return res


async def post_product_images(db: Session, raw_data: schemas.PostProductImages):
    product_id: int = raw_data.product_id
    image_url: str = raw_data.image_url
    is_primary: int = raw_data.is_primary
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "image_url": image_url,
        "created_at": created_at,
        "is_primary": is_primary,
        "product_id": product_id,
    }
    new_product_images = models.ProductImages(**record_to_be_added)
    db.add(new_product_images)
    db.commit()
    db.refresh(new_product_images)
    product_images_inserted_record = new_product_images.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_images_inserted_record": product_images_inserted_record},
    }
    return res


async def get_products_id(db: Session, id: int):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    products_one = query.first()

    products_one = (
        (
            products_one.to_dict()
            if hasattr(products_one, "to_dict")
            else vars(products_one)
        )
        if products_one
        else products_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_one": products_one},
    }
    return res


async def post_products(db: Session, raw_data: schemas.PostProducts):
    sku: str = raw_data.sku
    name: str = raw_data.name
    price: float = raw_data.price
    stock_quantity: int = raw_data.stock_quantity
    category: str = raw_data.category
    is_prescription_required: int = raw_data.is_prescription_required
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "sku": sku,
        "name": name,
        "price": price,
        "category": category,
        "created_at": created_at,
        "stock_quantity": stock_quantity,
        "is_prescription_required": is_prescription_required,
    }
    new_products = models.Products(**record_to_be_added)
    db.add(new_products)
    db.commit()
    db.refresh(new_products)
    products_inserted_record = new_products.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_inserted_record": products_inserted_record},
    }
    return res


async def put_products_id(db: Session, raw_data: schemas.PutProductsId):
    id: int = raw_data.id
    sku: str = raw_data.sku
    name: str = raw_data.name
    price: float = raw_data.price
    stock_quantity: int = raw_data.stock_quantity
    category: str = raw_data.category
    is_prescription_required: int = raw_data.is_prescription_required
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))
    products_edited_record = query.first()

    if products_edited_record:
        for key, value in {
            "id": id,
            "sku": sku,
            "name": name,
            "price": price,
            "category": category,
            "created_at": created_at,
            "stock_quantity": stock_quantity,
            "is_prescription_required": is_prescription_required,
        }.items():
            setattr(products_edited_record, key, value)

        db.commit()
        db.refresh(products_edited_record)

        products_edited_record = (
            products_edited_record.to_dict()
            if hasattr(products_edited_record, "to_dict")
            else vars(products_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_edited_record": products_edited_record},
    }
    return res


async def delete_products_id(db: Session, id: int):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        products_deleted = record_to_delete.to_dict()
    else:
        products_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_deleted": products_deleted},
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


async def delete_product_images_id(db: Session, id: int):

    query = db.query(models.ProductImages)
    query = query.filter(and_(models.ProductImages.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        product_images_deleted = record_to_delete.to_dict()
    else:
        product_images_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_images_deleted": product_images_deleted},
    }
    return res


async def post_order_items(db: Session, raw_data: schemas.PostOrderItems):
    order_id: int = raw_data.order_id
    product_id: int = raw_data.product_id
    quantity: int = raw_data.quantity
    unit_price: float = raw_data.unit_price

    record_to_be_added = {
        "order_id": order_id,
        "quantity": quantity,
        "product_id": product_id,
        "unit_price": unit_price,
    }
    new_order_items = models.OrderItems(**record_to_be_added)
    db.add(new_order_items)
    db.commit()
    db.refresh(new_order_items)
    order_items_inserted_record = new_order_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_inserted_record": order_items_inserted_record},
    }
    return res


async def delete_order_items_id(db: Session, id: int):

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        order_items_deleted = record_to_delete.to_dict()
    else:
        order_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_deleted": order_items_deleted},
    }
    return res


async def get_orders_id(db: Session, id: int):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))

    orders_one = query.first()

    orders_one = (
        (orders_one.to_dict() if hasattr(orders_one, "to_dict") else vars(orders_one))
        if orders_one
        else orders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_one": orders_one},
    }
    return res


async def post_orders(db: Session, raw_data: schemas.PostOrders):
    user_id: int = raw_data.user_id
    total_amount: float = raw_data.total_amount
    order_status: str = raw_data.order_status
    shipping_address_json: str = raw_data.shipping_address_json
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "user_id": user_id,
        "created_at": created_at,
        "order_status": order_status,
        "total_amount": total_amount,
        "shipping_address_json": shipping_address_json,
    }
    new_orders = models.Orders(**record_to_be_added)
    db.add(new_orders)
    db.commit()
    db.refresh(new_orders)
    orders_inserted_record = new_orders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_inserted_record": orders_inserted_record},
    }
    return res


async def put_orders_id(db: Session, raw_data: schemas.PutOrdersId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    total_amount: float = raw_data.total_amount
    order_status: str = raw_data.order_status
    shipping_address_json: str = raw_data.shipping_address_json
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))
    orders_edited_record = query.first()

    if orders_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "created_at": created_at,
            "order_status": order_status,
            "total_amount": total_amount,
            "shipping_address_json": shipping_address_json,
        }.items():
            setattr(orders_edited_record, key, value)

        db.commit()
        db.refresh(orders_edited_record)

        orders_edited_record = (
            orders_edited_record.to_dict()
            if hasattr(orders_edited_record, "to_dict")
            else vars(orders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_edited_record": orders_edited_record},
    }
    return res


async def delete_orders_id(db: Session, id: int):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        orders_deleted = record_to_delete.to_dict()
    else:
        orders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_deleted": orders_deleted},
    }
    return res


async def post_symptom_mappings(db: Session, raw_data: schemas.PostSymptomMappings):
    symptom_cluster_name: str = raw_data.symptom_cluster_name
    keywords_json: str = raw_data.keywords_json
    priority_score: int = raw_data.priority_score
    is_active: int = raw_data.is_active
    reviewed_by_user_id: int = raw_data.reviewed_by_user_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "is_active": is_active,
        "created_at": created_at,
        "keywords_json": keywords_json,
        "priority_score": priority_score,
        "reviewed_by_user_id": reviewed_by_user_id,
        "symptom_cluster_name": symptom_cluster_name,
    }
    new_symptom_mappings = models.SymptomMappings(**record_to_be_added)
    db.add(new_symptom_mappings)
    db.commit()
    db.refresh(new_symptom_mappings)
    symptom_mappings_inserted_record = new_symptom_mappings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"symptom_mappings_inserted_record": symptom_mappings_inserted_record},
    }
    return res


async def put_symptom_mappings_id(db: Session, raw_data: schemas.PutSymptomMappingsId):
    id: int = raw_data.id
    symptom_cluster_name: str = raw_data.symptom_cluster_name
    keywords_json: str = raw_data.keywords_json
    priority_score: int = raw_data.priority_score
    is_active: int = raw_data.is_active
    reviewed_by_user_id: int = raw_data.reviewed_by_user_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.SymptomMappings)
    query = query.filter(and_(models.SymptomMappings.id == id))
    symptom_mappings_edited_record = query.first()

    if symptom_mappings_edited_record:
        for key, value in {
            "id": id,
            "is_active": is_active,
            "created_at": created_at,
            "keywords_json": keywords_json,
            "priority_score": priority_score,
            "reviewed_by_user_id": reviewed_by_user_id,
            "symptom_cluster_name": symptom_cluster_name,
        }.items():
            setattr(symptom_mappings_edited_record, key, value)

        db.commit()
        db.refresh(symptom_mappings_edited_record)

        symptom_mappings_edited_record = (
            symptom_mappings_edited_record.to_dict()
            if hasattr(symptom_mappings_edited_record, "to_dict")
            else vars(symptom_mappings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"symptom_mappings_edited_record": symptom_mappings_edited_record},
    }
    return res


async def get_recommendation_links(db: Session):

    query = db.query(models.RecommendationLinks)

    recommendation_links_all = query.all()
    recommendation_links_all = (
        [new_data.to_dict() for new_data in recommendation_links_all]
        if recommendation_links_all
        else recommendation_links_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recommendation_links_all": recommendation_links_all},
    }
    return res


async def get_order_items(db: Session):

    query = db.query(models.OrderItems)

    order_items_all = query.all()
    order_items_all = (
        [new_data.to_dict() for new_data in order_items_all]
        if order_items_all
        else order_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_all": order_items_all},
    }
    return res


async def get_recommendation_links_id(db: Session, id: int):

    query = db.query(models.RecommendationLinks)
    query = query.filter(and_(models.RecommendationLinks.id == id))

    recommendation_links_one = query.first()

    recommendation_links_one = (
        (
            recommendation_links_one.to_dict()
            if hasattr(recommendation_links_one, "to_dict")
            else vars(recommendation_links_one)
        )
        if recommendation_links_one
        else recommendation_links_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recommendation_links_one": recommendation_links_one},
    }
    return res


async def get_symptom_mappings_id(db: Session, id: int):

    query = db.query(models.SymptomMappings)
    query = query.filter(and_(models.SymptomMappings.id == id))

    symptom_mappings_one = query.first()

    symptom_mappings_one = (
        (
            symptom_mappings_one.to_dict()
            if hasattr(symptom_mappings_one, "to_dict")
            else vars(symptom_mappings_one)
        )
        if symptom_mappings_one
        else symptom_mappings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"symptom_mappings_one": symptom_mappings_one},
    }
    return res


async def delete_symptom_mappings_id(db: Session, id: int):

    query = db.query(models.SymptomMappings)
    query = query.filter(and_(models.SymptomMappings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        symptom_mappings_deleted = record_to_delete.to_dict()
    else:
        symptom_mappings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"symptom_mappings_deleted": symptom_mappings_deleted},
    }
    return res


async def get_products(db: Session):

    query = db.query(models.Products)

    products_all = query.all()
    products_all = (
        [new_data.to_dict() for new_data in products_all]
        if products_all
        else products_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_all": products_all},
    }
    return res


async def put_product_images_id(db: Session, raw_data: schemas.PutProductImagesId):
    id: int = raw_data.id
    product_id: int = raw_data.product_id
    image_url: str = raw_data.image_url
    is_primary: int = raw_data.is_primary
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.ProductImages)
    query = query.filter(and_(models.ProductImages.id == id))
    product_images_edited_record = query.first()

    if product_images_edited_record:
        for key, value in {
            "id": id,
            "image_url": image_url,
            "created_at": created_at,
            "is_primary": is_primary,
            "product_id": product_id,
        }.items():
            setattr(product_images_edited_record, key, value)

        db.commit()
        db.refresh(product_images_edited_record)

        product_images_edited_record = (
            product_images_edited_record.to_dict()
            if hasattr(product_images_edited_record, "to_dict")
            else vars(product_images_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_images_edited_record": product_images_edited_record},
    }
    return res


async def get_orders(db: Session):

    query = db.query(models.Orders)

    orders_all = query.all()
    orders_all = (
        [new_data.to_dict() for new_data in orders_all] if orders_all else orders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_all": orders_all},
    }
    return res


async def get_order_items_id(db: Session, id: int):

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.id == id))

    order_items_one = query.first()

    order_items_one = (
        (
            order_items_one.to_dict()
            if hasattr(order_items_one, "to_dict")
            else vars(order_items_one)
        )
        if order_items_one
        else order_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_one": order_items_one},
    }
    return res


async def get_product_images_id(db: Session, id: int):

    query = db.query(models.ProductImages)
    query = query.filter(and_(models.ProductImages.id == id))

    product_images_one = query.first()

    product_images_one = (
        (
            product_images_one.to_dict()
            if hasattr(product_images_one, "to_dict")
            else vars(product_images_one)
        )
        if product_images_one
        else product_images_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_images_one": product_images_one},
    }
    return res


async def put_order_items_id(db: Session, raw_data: schemas.PutOrderItemsId):
    id: int = raw_data.id
    order_id: int = raw_data.order_id
    product_id: int = raw_data.product_id
    quantity: int = raw_data.quantity
    unit_price: float = raw_data.unit_price

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.id == id))
    order_items_edited_record = query.first()

    if order_items_edited_record:
        for key, value in {
            "id": id,
            "order_id": order_id,
            "quantity": quantity,
            "product_id": product_id,
            "unit_price": unit_price,
        }.items():
            setattr(order_items_edited_record, key, value)

        db.commit()
        db.refresh(order_items_edited_record)

        order_items_edited_record = (
            order_items_edited_record.to_dict()
            if hasattr(order_items_edited_record, "to_dict")
            else vars(order_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_edited_record": order_items_edited_record},
    }
    return res
