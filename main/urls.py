from django.urls import path
from main import views


urlpatterns = [
    path("test/", views.test_api, name="test"),
    path("greeting/", views.salomlashish),
    path("create-comfort/", views.create_comforts_api),
    path("list-comfort/", views.list_comforts_api),
    path("add-source/", views.add_source_api)
]
