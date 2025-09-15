from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_tarefas, name='lista_tarefas'),
    path('tarefa/<int:pk>/', views.detalhe_tarefa, name='detalhe_tarefa'),
    path('nova/', views.criar_tarefa, name='criar_tarefa'),
    path('editar/<int:pk>/', views.editar_tarefa, name='editar_tarefa'),
    path('deletar/<int:pk>/', views.deletar_tarefa, name='deletar_tarefa'),
]