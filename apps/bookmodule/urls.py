from django.urls import path 
from . import views 
app_name = "books"
urlpatterns = [ 
    path('', views.index), 
    path('index2/<int:val1>/', views.index2),
    path('<int:bookId>', views.viewbook),
    path('', views.index, name= "books.index"), 
    path('list_books/', views.list_books, name= "books.list_books"), 
    path('<int:bookId>/', views.viewbook, name="books.view_one_book"), 
    path('aboutus/', views.aboutus, name="books.aboutus"),
    path('html5/all/', views.lab5, name='books.html5_all'),
    
     path('search/', views.search_books, name='search_books'),
     path('simple/query/', views.simple_query),
     path('complex/query', views.complex_query),
     path('lab8/task1', views.task1),
     path('lab8/task2', views.task2),
     path('lab8/task3', views.task3),
     path('lab8/task4', views.task4),
     path('lab8/task5', views.task5),
     path('lab8/task7', views.task7)
]

