from pydantic import BaseModel, PositiveInt


# Les paramètres d'URL arrivent sous forme de chaînes : Pydantic (en mode
# "lax", par défaut) les convertit en entier.
class CategoryIdParamSchema(BaseModel):
    id: PositiveInt