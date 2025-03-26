from django.urls import path
from .views import article_list, article_detail, article_delete, home, articleForm

urlpatterns = [
    path('', home),
    path('article_list', article_list),
    path('article_detail/<id>/', article_detail),
    path('<id>/delete/', article_delete),
    path('addArticle', articleForm)
]
