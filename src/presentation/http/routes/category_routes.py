from fastapi import APIRouter

from application.services.category_service import CategoryService
from persistence.mariadb.data_source import session_factory

from presentation.http.controllers.categories.get_category_by_id_controller import (
    GetCategoryByIdController,

)
from presentation.http.controllers.categories.list_categories_controller import (
    ListCategoriesController,
)

#- **Routeurs** : un **APIRouter** par ressource dans **src/presentation/http/routes**, 
# qui construit son service et ses contrôleurs, puis est monté dans **src/app.py**.

category_service = CategoryService(session_factory)

list_categories = ListCategoriesController(category_service)


get_category = GetCategoryByIdController(category_service)


category_routes = APIRouter()

category_routes.get("")(list_categories.handle)
category_routes.get("/{id}")(get_category.handle)


#//removed because it's not needed in this case
#category_routes.post("")(create_category.handle)


