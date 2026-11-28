
from pydantic import BaseModel, Field


class HousingInput(BaseModel):
    """
    Caractéristiques d'un logement en Californie.
    """

    longitude: float = Field(description="Longitude du logement")
    latitude: float = Field(description="Latitude du logement")

    housing_median_age: float = Field(
        ge=0,
        description="Âge médian des logements du secteur"
    )

    total_rooms: float = Field(
        gt=0,
        description="Nombre total de pièces"
    )

    total_bedrooms: float = Field(
        gt=0,
        description="Nombre total de chambres"
    )

    population: float = Field(
        gt=0,
        description="Population du secteur"
    )

    households: float = Field(
        gt=0,
        description="Nombre de ménages"
    )

    median_income: float = Field(
        gt=0,
        description="Revenu médian"
    )

    ocean_proximity: str = Field(
        description="Proximité de l'océan"
    )


class PredictionResponse(BaseModel):
    predicted_price: float
    currency: str = "USD"
    message: str
