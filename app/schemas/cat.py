from pydantic import BaseModel, Field


class CreateCatRequest(BaseModel):
    name: str
    breed: str
    birth_date: str | None = Field(None, alias="birthDate")
    gender: str | None = None  # "male", "female", "unknown"
    weight: float
    target_feeding_amount: int = Field(..., alias="targetFeedingAmount")  # 일일 목표 급여량 (g)
    feeding_per_meal: int = Field(..., alias="feedingPerMeal")  # 1회 급여량 (g)
    meals_per_day: int = Field(..., alias="mealsPerDay")  # 일일 급여 횟수
    food_type: str | None = Field(None, alias="foodType")  # 사료 종류
    color: str  # 아바타 색상 (hex)
    feeder_direction: int | None = Field(None, alias="feederDirection")  # 사료통 방향 (1 또는 2)

    class Config:
        populate_by_name = True


class UpdateCatRequest(BaseModel):
    name: str | None = None
    breed: str | None = None
    birth_date: str | None = Field(None, alias="birthDate")
    gender: str | None = None
    weight: float | None = None
    target_feeding_amount: int | None = Field(None, alias="targetFeedingAmount")
    feeding_per_meal: int | None = Field(None, alias="feedingPerMeal")
    meals_per_day: int | None = Field(None, alias="mealsPerDay")
    food_type: str | None = Field(None, alias="foodType")
    color: str | None = None
    feeder_direction: int | None = Field(None, alias="feederDirection")  # 사료통 방향 (1 또는 2)

    class Config:
        populate_by_name = True


class CatDto(BaseModel):
    id: int
    name: str
    breed: str
    birth_date: str | None = Field(None, alias="birthDate")
    gender: str | None = None
    weight: float
    target_feeding_amount: int = Field(..., alias="targetFeedingAmount")
    feeding_per_meal: int = Field(..., alias="feedingPerMeal")
    meals_per_day: int = Field(..., alias="mealsPerDay")
    food_type: str | None = Field(None, alias="foodType")
    color: str
    feeder_direction: int | None = Field(None, alias="feederDirection")  # 사료통 방향 (1 또는 2)
    created_at: str = Field(..., alias="createdAt")

    class Config:
        from_attributes = True
        populate_by_name = True


class CatResponse(BaseModel):
    data: list[CatDto]


class SingleCatResponse(BaseModel):
    data: CatDto
