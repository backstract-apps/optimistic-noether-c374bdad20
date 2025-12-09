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


async def post_recipes(db: Session, raw_data: schemas.PostRecipes):
    name: str = raw_data.name
    instructions: str = raw_data.instructions
    nutritional_data_json: str = raw_data.nutritional_data_json
    is_user_created: int = raw_data.is_user_created
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "instructions": instructions,
        "created_at_dt": created_at_dt,
        "is_user_created": is_user_created,
        "nutritional_data_json": nutritional_data_json,
    }
    new_recipes = models.Recipes(**record_to_be_added)
    db.add(new_recipes)
    db.commit()
    db.refresh(new_recipes)
    recipes_inserted_record = new_recipes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_inserted_record": recipes_inserted_record},
    }
    return res


async def get_plan_meals_id(db: Session, id: int):

    query = db.query(models.PlanMeals)
    query = query.filter(and_(models.PlanMeals.id == id))

    plan_meals_one = query.first()

    plan_meals_one = (
        (
            plan_meals_one.to_dict()
            if hasattr(plan_meals_one, "to_dict")
            else vars(plan_meals_one)
        )
        if plan_meals_one
        else plan_meals_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"plan_meals_one": plan_meals_one},
    }
    return res


async def put_plan_meals_id(db: Session, raw_data: schemas.PutPlanMealsId):
    id: int = raw_data.id
    meal_plan_id: int = raw_data.meal_plan_id
    recipe_id: int = raw_data.recipe_id
    day_of_plan: int = raw_data.day_of_plan
    meal_type: str = raw_data.meal_type
    serving_count: float = raw_data.serving_count

    query = db.query(models.PlanMeals)
    query = query.filter(and_(models.PlanMeals.id == id))
    plan_meals_edited_record = query.first()

    if plan_meals_edited_record:
        for key, value in {
            "id": id,
            "meal_type": meal_type,
            "recipe_id": recipe_id,
            "day_of_plan": day_of_plan,
            "meal_plan_id": meal_plan_id,
            "serving_count": serving_count,
        }.items():
            setattr(plan_meals_edited_record, key, value)

        db.commit()
        db.refresh(plan_meals_edited_record)

        plan_meals_edited_record = (
            plan_meals_edited_record.to_dict()
            if hasattr(plan_meals_edited_record, "to_dict")
            else vars(plan_meals_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"plan_meals_edited_record": plan_meals_edited_record},
    }
    return res


async def get_plan_meals(db: Session):

    query = db.query(models.PlanMeals)

    plan_meals_all = query.all()
    plan_meals_all = (
        [new_data.to_dict() for new_data in plan_meals_all]
        if plan_meals_all
        else plan_meals_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"plan_meals_all": plan_meals_all},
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


async def get_food_entries(db: Session):

    query = db.query(models.FoodEntries)

    food_entries_all = query.all()
    food_entries_all = (
        [new_data.to_dict() for new_data in food_entries_all]
        if food_entries_all
        else food_entries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_entries_all": food_entries_all},
    }
    return res


async def put_food_entries_id(db: Session, raw_data: schemas.PutFoodEntriesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    recipe_id: int = raw_data.recipe_id
    food_name: str = raw_data.food_name
    serving_size_g: float = raw_data.serving_size_g
    logged_at_dt: str = convert_to_datetime(raw_data.logged_at_dt)

    query = db.query(models.FoodEntries)
    query = query.filter(and_(models.FoodEntries.id == id))
    food_entries_edited_record = query.first()

    if food_entries_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "food_name": food_name,
            "recipe_id": recipe_id,
            "logged_at_dt": logged_at_dt,
            "serving_size_g": serving_size_g,
        }.items():
            setattr(food_entries_edited_record, key, value)

        db.commit()
        db.refresh(food_entries_edited_record)

        food_entries_edited_record = (
            food_entries_edited_record.to_dict()
            if hasattr(food_entries_edited_record, "to_dict")
            else vars(food_entries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_entries_edited_record": food_entries_edited_record},
    }
    return res


async def get_meal_plans_id(db: Session, id: int):

    query = db.query(models.MealPlans)
    query = query.filter(and_(models.MealPlans.id == id))

    meal_plans_one = query.first()

    meal_plans_one = (
        (
            meal_plans_one.to_dict()
            if hasattr(meal_plans_one, "to_dict")
            else vars(meal_plans_one)
        )
        if meal_plans_one
        else meal_plans_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_one": meal_plans_one},
    }
    return res


async def post_meal_plans(db: Session, raw_data: schemas.PostMealPlans):
    user_id: int = raw_data.user_id
    start_date_dt: str = convert_to_datetime(raw_data.start_date_dt)
    target_calories: int = raw_data.target_calories
    is_active: int = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "is_active": is_active,
        "created_at_dt": created_at_dt,
        "start_date_dt": start_date_dt,
        "target_calories": target_calories,
    }
    new_meal_plans = models.MealPlans(**record_to_be_added)
    db.add(new_meal_plans)
    db.commit()
    db.refresh(new_meal_plans)
    meal_plans_inserted_record = new_meal_plans.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_inserted_record": meal_plans_inserted_record},
    }
    return res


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
    current_weight_kg: float = raw_data.current_weight_kg
    dietary_restrictions_json: str = raw_data.dietary_restrictions_json
    is_premium: int = raw_data.is_premium
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "is_premium": is_premium,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
        "current_weight_kg": current_weight_kg,
        "dietary_restrictions_json": dietary_restrictions_json,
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


async def get_food_entries_id(db: Session, id: int):

    query = db.query(models.FoodEntries)
    query = query.filter(and_(models.FoodEntries.id == id))

    food_entries_one = query.first()

    food_entries_one = (
        (
            food_entries_one.to_dict()
            if hasattr(food_entries_one, "to_dict")
            else vars(food_entries_one)
        )
        if food_entries_one
        else food_entries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_entries_one": food_entries_one},
    }
    return res


async def post_food_entries(db: Session, raw_data: schemas.PostFoodEntries):
    user_id: int = raw_data.user_id
    recipe_id: int = raw_data.recipe_id
    food_name: str = raw_data.food_name
    serving_size_g: float = raw_data.serving_size_g
    logged_at_dt: str = convert_to_datetime(raw_data.logged_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "food_name": food_name,
        "recipe_id": recipe_id,
        "logged_at_dt": logged_at_dt,
        "serving_size_g": serving_size_g,
    }
    new_food_entries = models.FoodEntries(**record_to_be_added)
    db.add(new_food_entries)
    db.commit()
    db.refresh(new_food_entries)
    food_entries_inserted_record = new_food_entries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_entries_inserted_record": food_entries_inserted_record},
    }
    return res


async def delete_food_entries_id(db: Session, id: int):

    query = db.query(models.FoodEntries)
    query = query.filter(and_(models.FoodEntries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        food_entries_deleted = record_to_delete.to_dict()
    else:
        food_entries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_entries_deleted": food_entries_deleted},
    }
    return res


async def get_recipes(db: Session):

    query = db.query(models.Recipes)

    recipes_all = query.all()
    recipes_all = (
        [new_data.to_dict() for new_data in recipes_all] if recipes_all else recipes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_all": recipes_all},
    }
    return res


async def post_plan_meals(db: Session, raw_data: schemas.PostPlanMeals):
    meal_plan_id: int = raw_data.meal_plan_id
    recipe_id: int = raw_data.recipe_id
    day_of_plan: int = raw_data.day_of_plan
    meal_type: str = raw_data.meal_type
    serving_count: float = raw_data.serving_count

    record_to_be_added = {
        "meal_type": meal_type,
        "recipe_id": recipe_id,
        "day_of_plan": day_of_plan,
        "meal_plan_id": meal_plan_id,
        "serving_count": serving_count,
    }
    new_plan_meals = models.PlanMeals(**record_to_be_added)
    db.add(new_plan_meals)
    db.commit()
    db.refresh(new_plan_meals)
    plan_meals_inserted_record = new_plan_meals.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"plan_meals_inserted_record": plan_meals_inserted_record},
    }
    return res


async def put_recipes_id(db: Session, raw_data: schemas.PutRecipesId):
    id: int = raw_data.id
    name: str = raw_data.name
    instructions: str = raw_data.instructions
    nutritional_data_json: str = raw_data.nutritional_data_json
    is_user_created: int = raw_data.is_user_created
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))
    recipes_edited_record = query.first()

    if recipes_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "instructions": instructions,
            "created_at_dt": created_at_dt,
            "is_user_created": is_user_created,
            "nutritional_data_json": nutritional_data_json,
        }.items():
            setattr(recipes_edited_record, key, value)

        db.commit()
        db.refresh(recipes_edited_record)

        recipes_edited_record = (
            recipes_edited_record.to_dict()
            if hasattr(recipes_edited_record, "to_dict")
            else vars(recipes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_edited_record": recipes_edited_record},
    }
    return res


async def delete_meal_plans_id(db: Session, id: int):

    query = db.query(models.MealPlans)
    query = query.filter(and_(models.MealPlans.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        meal_plans_deleted = record_to_delete.to_dict()
    else:
        meal_plans_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_deleted": meal_plans_deleted},
    }
    return res


async def get_recipes_id(db: Session, id: int):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    recipes_one = query.first()

    recipes_one = (
        (
            recipes_one.to_dict()
            if hasattr(recipes_one, "to_dict")
            else vars(recipes_one)
        )
        if recipes_one
        else recipes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_one": recipes_one},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    current_weight_kg: float = raw_data.current_weight_kg
    dietary_restrictions_json: str = raw_data.dietary_restrictions_json
    is_premium: int = raw_data.is_premium
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "is_premium": is_premium,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
            "current_weight_kg": current_weight_kg,
            "dietary_restrictions_json": dietary_restrictions_json,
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


async def delete_plan_meals_id(db: Session, id: int):

    query = db.query(models.PlanMeals)
    query = query.filter(and_(models.PlanMeals.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        plan_meals_deleted = record_to_delete.to_dict()
    else:
        plan_meals_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"plan_meals_deleted": plan_meals_deleted},
    }
    return res


async def get_meal_plans(db: Session):

    query = db.query(models.MealPlans)

    meal_plans_all = query.all()
    meal_plans_all = (
        [new_data.to_dict() for new_data in meal_plans_all]
        if meal_plans_all
        else meal_plans_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_all": meal_plans_all},
    }
    return res


async def delete_recipes_id(db: Session, id: int):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        recipes_deleted = record_to_delete.to_dict()
    else:
        recipes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_deleted": recipes_deleted},
    }
    return res


async def put_meal_plans_id(db: Session, raw_data: schemas.PutMealPlansId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    start_date_dt: str = convert_to_datetime(raw_data.start_date_dt)
    target_calories: int = raw_data.target_calories
    is_active: int = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.MealPlans)
    query = query.filter(and_(models.MealPlans.id == id))
    meal_plans_edited_record = query.first()

    if meal_plans_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "is_active": is_active,
            "created_at_dt": created_at_dt,
            "start_date_dt": start_date_dt,
            "target_calories": target_calories,
        }.items():
            setattr(meal_plans_edited_record, key, value)

        db.commit()
        db.refresh(meal_plans_edited_record)

        meal_plans_edited_record = (
            meal_plans_edited_record.to_dict()
            if hasattr(meal_plans_edited_record, "to_dict")
            else vars(meal_plans_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_edited_record": meal_plans_edited_record},
    }
    return res
