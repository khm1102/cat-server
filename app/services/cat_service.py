from datetime import date
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.cat import Cat
from app.schemas.cat import (
    CatResponse,
    CreateCatRequest,
    SingleCatResponse,
    UpdateCatRequest,
    CatDto,
)


async def get_cats(db: AsyncSession, user_id: str) -> CatResponse:
    result = await db.execute(
        select(Cat).where(Cat.user_id == int(user_id))
    )
    cats = result.scalars().all()
    cat_dtos = [
        CatDto(
            id=cat.id,
            name=cat.name,
            breed=cat.breed,
            birthDate=cat.birth_date.isoformat() if cat.birth_date else None,
            gender=cat.gender,
            weight=cat.weight,
            targetFeedingAmount=cat.target_feeding_amount,
            feedingPerMeal=cat.feeding_per_meal,
            mealsPerDay=cat.meals_per_day,
            foodType=cat.food_type,
            color=cat.color,
            feederDirection=cat.feeder_direction,
            createdAt=cat.created_at.isoformat()
        )
        for cat in cats
    ]
    return CatResponse(data=cat_dtos)


async def get_cat(db: AsyncSession, user_id: str, cat_id: int) -> SingleCatResponse:
    result = await db.execute(
        select(Cat).where(Cat.id == cat_id, Cat.user_id == int(user_id))
    )
    cat = result.scalar_one_or_none()
    if not cat:
        from app.exceptions.http import NotFoundException
        raise NotFoundException("Cat not found")
    
    cat_dto = CatDto(
        id=cat.id,
        name=cat.name,
        breed=cat.breed,
        birthDate=cat.birth_date.isoformat() if cat.birth_date else None,
        gender=cat.gender,
        weight=cat.weight,
        targetFeedingAmount=cat.target_feeding_amount,
        feedingPerMeal=cat.feeding_per_meal,
        mealsPerDay=cat.meals_per_day,
        foodType=cat.food_type,
        color=cat.color,
        feederDirection=cat.feeder_direction,
        createdAt=cat.created_at.isoformat()
    )
    return SingleCatResponse(data=cat_dto)


async def create_cat(db: AsyncSession, user_id: str, request: CreateCatRequest) -> SingleCatResponse:
    birth_date = None
    if request.birth_date:
        birth_date = date.fromisoformat(request.birth_date)
    
    cat = Cat(
        user_id=int(user_id),
        name=request.name,
        breed=request.breed,
        birth_date=birth_date,
        gender=request.gender,
        weight=request.weight,
        target_feeding_amount=request.target_feeding_amount,
        feeding_per_meal=request.feeding_per_meal,
        meals_per_day=request.meals_per_day,
        food_type=request.food_type,
        color=request.color,
        feeder_direction=request.feeder_direction
    )
    db.add(cat)
    await db.commit()
    await db.refresh(cat)
    
    cat_dto = CatDto(
        id=cat.id,
        name=cat.name,
        breed=cat.breed,
        birthDate=cat.birth_date.isoformat() if cat.birth_date else None,
        gender=cat.gender,
        weight=cat.weight,
        targetFeedingAmount=cat.target_feeding_amount,
        feedingPerMeal=cat.feeding_per_meal,
        mealsPerDay=cat.meals_per_day,
        foodType=cat.food_type,
        color=cat.color,
        feederDirection=cat.feeder_direction,
        createdAt=cat.created_at.isoformat()
    )
    return SingleCatResponse(data=cat_dto)


async def update_cat(
    db: AsyncSession, user_id: str, cat_id: int, request: UpdateCatRequest
) -> SingleCatResponse:
    result = await db.execute(
        select(Cat).where(Cat.id == cat_id, Cat.user_id == int(user_id))
    )
    cat = result.scalar_one_or_none()
    if not cat:
        from app.exceptions.http import NotFoundException
        raise NotFoundException("Cat not found")
    
    if request.name is not None:
        cat.name = request.name
    if request.breed is not None:
        cat.breed = request.breed
    if request.birth_date is not None:
        cat.birth_date = date.fromisoformat(request.birth_date) if request.birth_date else None
    if request.gender is not None:
        cat.gender = request.gender
    if request.weight is not None:
        cat.weight = request.weight
    if request.target_feeding_amount is not None:
        cat.target_feeding_amount = request.target_feeding_amount
    if request.feeding_per_meal is not None:
        cat.feeding_per_meal = request.feeding_per_meal
    if request.meals_per_day is not None:
        cat.meals_per_day = request.meals_per_day
    if request.food_type is not None:
        cat.food_type = request.food_type
    if request.color is not None:
        cat.color = request.color
    if request.feeder_direction is not None:
        cat.feeder_direction = request.feeder_direction
    
    await db.commit()
    await db.refresh(cat)
    
    cat_dto = CatDto(
        id=cat.id,
        name=cat.name,
        breed=cat.breed,
        birthDate=cat.birth_date.isoformat() if cat.birth_date else None,
        gender=cat.gender,
        weight=cat.weight,
        targetFeedingAmount=cat.target_feeding_amount,
        feedingPerMeal=cat.feeding_per_meal,
        mealsPerDay=cat.meals_per_day,
        foodType=cat.food_type,
        color=cat.color,
        feederDirection=cat.feeder_direction,
        createdAt=cat.created_at.isoformat()
    )
    return SingleCatResponse(data=cat_dto)


async def delete_cat(db: AsyncSession, user_id: str, cat_id: int) -> None:
    result = await db.execute(
        select(Cat).where(Cat.id == cat_id, Cat.user_id == int(user_id))
    )
    cat = result.scalar_one_or_none()
    if not cat:
        from app.exceptions.http import NotFoundException
        raise NotFoundException("Cat not found")
    await db.delete(cat)
    await db.commit()
