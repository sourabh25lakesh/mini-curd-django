from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('update/<int:note_id>/', views.update_note, name='update_note'),
    path('delete/<int:note_id>/', views.delete_note, name='delete_note'),
     path("history/", views.history, name="history"),

    path("restore/<int:note_id>/", views.restore_note, name="restore_note"),

    path("permanent-delete/<int:note_id>/",
         views.permanent_delete,
         name="permanent_delete"),

]