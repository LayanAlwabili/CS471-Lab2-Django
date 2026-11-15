from django.urls import path
from . import views

urlpatterns = [
    # ======================================
    # Previous Labs - Keep Existing URLs
    # ======================================

    path('', views.index),
    path('index2/<int:val1>/', views.index2),
    path('<int:bookId>', views.viewbook),

    # ======================================
    # Lab 4 - HTML and CSS Pages
    # ======================================

    # Home page
    path('lab4/', views.lab4_index, name='books.index'),

    # List of books
    path('lab4/list_books/', views.lab4_list_books, name='books.list_books'),

    # One book details
    path('lab4/<int:bookId>/', views.lab4_viewbook, name='books.view_one_book'),

    # About Us page
    path('lab4/aboutus/', views.lab4_aboutus, name='books.aboutus'),
    # Lab 5 - Task 1: HTML Links
    path('html5/links', views.lab5_links, name='books.lab5_links'),
    # Lab 5 - Task 2: Text Formatting
    path('html5/text/formatting', views.lab5_formatting, name='books.lab5_formatting'),
    # Lab 5 - Task 3: Nested Lists
    path('html5/listing', views.lab5_listing, name='books.lab5_listing'),
    # Lab 5 - Task 4: HTML Tables
    path('html5/tables', views.lab5_tables, name='books.lab5_tables'),
    # Lab 6 - Task 1: Search Form
    path('search', views.search_books, name='books.search'),
    # Lab 7 - Simple Query
    path('simple/query', views.simple_query, name='books.simple_query'),
    path('complex/query', views.complex_query, name='books.complex_query'),
    path('lab8/task1/', views.lab8_task1, name='books.lab8_task1'),
    path('lab8/task2', views.lab8_task2, name='books.lab8_task2'),
    path('lab8/task3', views.lab8_task3, name='books.lab8_task3'),
    path('lab8/task4', views.lab8_task4, name='books.lab8_task4'),
    path('lab8/task5', views.lab8_task5, name='books.lab8_task5'),
    path('lab8/task7', views.lab8_task7, name='books.lab8_task7'),
]