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
    #Lab 8
    path('lab8/task1/', views.lab8_task1, name='books.lab8_task1'),
    path('lab8/task2', views.lab8_task2, name='books.lab8_task2'),
    path('lab8/task3', views.lab8_task3, name='books.lab8_task3'),
    path('lab8/task4', views.lab8_task4, name='books.lab8_task4'),
    path('lab8/task5', views.lab8_task5, name='books.lab8_task5'),
    path('lab8/task7', views.lab8_task7, name='books.lab8_task7'),
    path('lab9/task1', views.lab9_task1, name='lab9_task1'),
    path('lab9/task2', views.lab9_task2, name='lab9_task2'),
    path('lab9/task3', views.lab9_task3, name='lab9_task3'),
    path('lab9/task4', views.lab9_task4, name='lab9_task4'),
    path('lab9/task5', views.lab9_task5, name='lab9_task5'),
    path('lab9/task6', views.lab9_task6, name='lab9_task6'),
    # Lab 10 - Part 1
    path('lab9_part1/listbooks', views.lab10_listbooks, name='lab10_listbooks'),
    path('lab9_part1/addbook', views.lab10_addbook, name='lab10_addbook'),
    path('lab9_part1/editbook/<int:id>', views.lab10_editbook, name='lab10_editbook'),
    path('lab9_part1/deletebook/<int:id>', views.lab10_deletebook, name='lab10_deletebook'),
    # Lab 10 - Part 2
    path('lab9_part2/listbooks', views.lab10_part2_listbooks, name='lab10_part2_listbooks'),
    path('lab9_part2/addbook', views.lab10_part2_addbook, name='lab10_part2_addbook'),
    path('lab9_part2/editbook/<int:id>', views.lab10_part2_editbook, name='lab10_part2_editbook'),
    path('lab9_part2/deletebook/<int:id>', views.lab10_part2_deletebook, name='lab10_part2_deletebook'),
    # Lab 11 - Task 1
    path('lab11/task1/', views.lab11_task1, name='lab11_task1'),
    path('lab11/task1/edit/<int:id>/', views.lab11_edit_student),
    path('lab11/task1/delete/<int:id>/', views.lab11_delete_student),
    path('lab11/task1/address/add/', views.lab11_add_address, {'task': 1}),

    # Lab 11 - Task 2
    path('lab11/task2/', views.lab11_task2, name='lab11_task2'),
    path('lab11/task2/edit/<int:id>/', views.lab11_edit_student2),
    path('lab11/task2/delete/<int:id>/', views.lab11_delete_student2),
    path('lab11/task2/address/add/', views.lab11_add_address, {'task': 2}),

    # Lab 11 - Task 3
    path('lab11/task3/', views.lab11_task3, name='lab11_task3'),
    path('lab11/task3/edit/<int:id>/', views.lab11_edit_product),
    path('lab11/task3/delete/<int:id>/', views.lab11_delete_product),
]