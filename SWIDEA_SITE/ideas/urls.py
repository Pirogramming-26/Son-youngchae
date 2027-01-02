from django.urls import path
from . import views

app_name = 'ideas'

urlpatterns = [
    path('', views.idea_list, name='list'),

    path('ideas/create/', views.idea_create, name='create'),
    path('ideas/<int:pk>/', views.idea_detail, name='detail'),
    path('ideas/<int:pk>/update/', views.idea_update, name='update'),
    path('ideas/<int:pk>/delete/', views.idea_delete, name='delete'),

    path('ideas/<int:pk>/star/', views.toggle_star, name='toggle_star'),
    path('ideas/<int:pk>/interest/', views.update_interest, name='interest'),

    path('mypage/', views.mypage, name='mypage'),
]