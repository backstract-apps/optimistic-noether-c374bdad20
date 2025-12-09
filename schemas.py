from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    current_weight_kg: Optional[float]=None
    dietary_restrictions_json: Optional[str]=None
    is_premium: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    current_weight_kg: Optional[float]=None
    dietary_restrictions_json: Optional[str]=None
    is_premium: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    name: Optional[str]=None
    instructions: Optional[str]=None
    nutritional_data_json: Optional[str]=None
    is_user_created: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadRecipes(BaseModel):
    name: Optional[str]=None
    instructions: Optional[str]=None
    nutritional_data_json: Optional[str]=None
    is_user_created: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MealPlans(BaseModel):
    user_id: Optional[int]=None
    start_date_dt: Optional[Any]=None
    target_calories: Optional[int]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadMealPlans(BaseModel):
    user_id: Optional[int]=None
    start_date_dt: Optional[Any]=None
    target_calories: Optional[int]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class FoodEntries(BaseModel):
    user_id: Optional[int]=None
    recipe_id: Optional[int]=None
    food_name: Optional[str]=None
    serving_size_g: Optional[float]=None
    logged_at_dt: Optional[Any]=None


class ReadFoodEntries(BaseModel):
    user_id: Optional[int]=None
    recipe_id: Optional[int]=None
    food_name: Optional[str]=None
    serving_size_g: Optional[float]=None
    logged_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PlanMeals(BaseModel):
    meal_plan_id: Optional[int]=None
    recipe_id: Optional[int]=None
    day_of_plan: Optional[int]=None
    meal_type: Optional[str]=None
    serving_count: Optional[float]=None


class ReadPlanMeals(BaseModel):
    meal_plan_id: Optional[int]=None
    recipe_id: Optional[int]=None
    day_of_plan: Optional[int]=None
    meal_type: Optional[str]=None
    serving_count: Optional[float]=None
    class Config:
        from_attributes = True




class PostRecipes(BaseModel):
    name: Optional[str]=None
    instructions: Optional[str]=None
    nutritional_data_json: Optional[str]=None
    is_user_created: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPlanMealsId(BaseModel):
    id: int = Field(...)
    meal_plan_id: Optional[int]=None
    recipe_id: Optional[int]=None
    day_of_plan: Optional[int]=None
    meal_type: Optional[str]=None
    serving_count: Optional[Any]=None

    class Config:
        from_attributes = True



class PutFoodEntriesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    recipe_id: Optional[int]=None
    food_name: Optional[str]=None
    serving_size_g: Optional[Any]=None
    logged_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMealPlans(BaseModel):
    user_id: Optional[int]=None
    start_date_dt: Optional[str]=None
    target_calories: Optional[int]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    current_weight_kg: Optional[Any]=None
    dietary_restrictions_json: Optional[str]=None
    is_premium: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFoodEntries(BaseModel):
    user_id: Optional[int]=None
    recipe_id: Optional[int]=None
    food_name: Optional[str]=None
    serving_size_g: Optional[Any]=None
    logged_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlanMeals(BaseModel):
    meal_plan_id: Optional[int]=None
    recipe_id: Optional[int]=None
    day_of_plan: Optional[int]=None
    meal_type: Optional[str]=None
    serving_count: Optional[Any]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    instructions: Optional[str]=None
    nutritional_data_json: Optional[str]=None
    is_user_created: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    current_weight_kg: Optional[Any]=None
    dietary_restrictions_json: Optional[str]=None
    is_premium: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealPlansId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    start_date_dt: Optional[str]=None
    target_calories: Optional[int]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetPlanMealsIdQueryParams(BaseModel):
    """Query parameter validation for get_plan_meals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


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


class GetFoodEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_food_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePlanMealsIdQueryParams(BaseModel):
    """Query parameter validation for delete_plan_meals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
