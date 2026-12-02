from django.http import HttpResponse
from django.shortcuts import render
from .models import Book
from django.db.models import Q
from django.db.models import Count, Sum, Avg, Max, Min
from .models import Student, Address
from django.db.models import OuterRef, Subquery
from .models import Publisher
from django.db.models import Avg, Min, Max, Count, Q
from .models import Publisher, Book
from django.shortcuts import render, redirect, get_object_or_404
from .models import Book
from .forms import BookForm
from django.db.models import Sum, F, FloatField, ExpressionWrapper
from django.shortcuts import render
from .models import Book
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, Address, Student2, Address2, Product
from .forms import StudentForm, Student2Form, ProductForm
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST




def index(request):
    name = request.GET.get("name") or "world!"
    return render(request, "bookmodule/index.html", {"name" : name})

def index2(request, val1 = 0):
    return HttpResponse("value1 = " + str(val1))

def viewbook(request, bookId):
    # assume that we have the following books somewhere (e.g. database)
    book1 = {'id': 123, 'title': 'Continuous Delivery', 'author': 'J. Humble and D. Farley'}
    book2 = {'id': 456, 'title': 'Secrets of Reverse Engineering', 'author': 'E. Eilam'}

    targetBook = None

    if book1['id'] == bookId:
        targetBook = book1

    if book2['id'] == bookId:
        targetBook = book2

    context = {'book': targetBook}

    return render(request, 'bookmodule/show.html', context)
# ==========================================
# Lab 4 - HTML and CSS Pages
# ==========================================

# Display the home page
def lab4_index(request):
    return render(request, 'bookmodule/lab4_index.html')


# Display the list of books
def lab4_list_books(request):
    return render(request, 'bookmodule/list_books.html')


# Display one book details
def lab4_viewbook(request, bookId):
    return render(request, 'bookmodule/one_book.html')


# Display the About Us page
def lab4_aboutus(request):
    return render(request, 'bookmodule/aboutus.html')
# Lab 5 - Task 1: HTML Links
def lab5_links(request):
    return render(request, 'bookmodule/lab5_links.html')
# Lab 5 - Task 2: Text Formatting
def lab5_formatting(request):
    return render(request, 'bookmodule/lab5_formatting.html')
# Lab 5 - Task 3: Nested Lists
def lab5_listing(request):
    return render(request, 'bookmodule/lab5_listing.html')
# Lab 5 - Task 4: HTML Tables
def lab5_tables(request):
    return render(request, 'bookmodule/lab5_tables.html')
# Lab 6 - Handle Search Form
def search_books(request):
    if request.method == "POST":
        string = request.POST.get('keyword', '').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')

        books = __getBooksList()
        newBooks = []

        for item in books:
            contained = False

            if isTitle and string in item['title'].lower():
                contained = True

            if not contained and isAuthor and string in item['author'].lower():
                contained = True

            if contained:
                newBooks.append(item)

        return render(request, 'bookmodule/bookList.html', {'books': newBooks})

    return render(request, 'bookmodule/search.html')
# Lab 6 - Task 2: Books List
def __getBooksList():
    book1 = {'id': 12344321, 'title': 'Continuous Delivery', 'author': 'J.Humble and D. Farley'}
    book2 = {'id': 56788765, 'title': 'Reversing: Secrets of Reverse Engineering', 'author': 'E. Eilam'}
    book3 = {'id': 43211234, 'title': 'The Hundred-Page Machine Learning Book', 'author': 'Andriy Burkov'}
    return [book1, book2, book3]
#task 7 task 3
def simple_query(request):
    mybooks = Book.objects.filter(title__icontains='and')
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})
# Lab 7 - Task 4: Complex Query
def complex_query(request):
    mybooks = Book.objects.filter(author__isnull=False).filter(title__icontains='and').filter(edition__gte=2).exclude(price__lte=100)[:10]
    if len(mybooks) >= 1:
        return render(request, 'bookmodule/bookList.html', {'books': mybooks})
    else:
        return render(request, 'bookmodule/index.html')

# Lab 8 - Task 1: Q Operator
def lab8_task1(request):
    mybooks = Book.objects.filter(Q(price__lte=80))
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})
# Lab 8 - Task 2: Combining Q Operators
def lab8_task2(request):
    books = Book.objects.filter(
        Q(edition__gt=3) &
        (Q(title__icontains='qu') | Q(author__icontains='qu'))
    )
    return render(request, 'bookmodule/bookList.html', {'books': books})
# Lab 8 - Task 3: Q Operator with NOT
def lab8_task3(request):
    books = Book.objects.filter(
        ~Q(edition__gt=3) &
        (~Q(title__icontains='qu') | ~Q(author__icontains='qu'))
    )
    return render(request, 'bookmodule/bookList.html', {'books': books})
# Lab 8 - Task 4: Order Books by Title
def lab8_task4(request):
    books = Book.objects.all().order_by('title')
    return render(request, 'bookmodule/bookList.html', {'books': books})
# Lab 8 - Task 5: Aggregation Functions
def lab8_task5(request):
    results = Book.objects.aggregate(
        total_books=Count('id'),
        total_price=Sum('price'),
        average_price=Avg('price'),
        max_price=Max('price'),
        min_price=Min('price')
    )
    return render(request, 'bookmodule/lab8_task5.html', {'results': results})
# Lab 8 - Task 7: Count Students in Each City
def lab8_task7(request):
    cities = Address.objects.annotate(
        student_count=Count('student')
    )
    return render(request, 'bookmodule/lab8_task7.html', {'cities': cities})

# Lab 9 - Task 1

def lab9_task1(request):
    total = Book.objects.aggregate(total=Sum('quantity'))['total'] or 1

    books = Book.objects.annotate(
        availability=ExpressionWrapper(
            F('quantity') * 100.0 / total,
            output_field=FloatField()
        )
    )

    return render(request, 'bookmodule/lab9_task1.html', {
        'books': books
    })

# Lab 9 - Task 2

def lab9_task2(request):
    publishers = Publisher.objects.annotate(
        total_stock=Sum('book__quantity')
    )

    return render(request, 'bookmodule/lab9_task2.html', {
        'publishers': publishers
    })

# Lab 9 - Task 3

def lab9_task3(request):
    oldest_book = Book.objects.filter(
        publisher=OuterRef('pk'),
        pubdate__isnull=False
    ).order_by('pubdate', 'pk')

    publishers = Publisher.objects.annotate(
        oldest_title=Subquery(oldest_book.values('title')[:1]),
        oldest_date=Subquery(oldest_book.values('pubdate')[:1])
    )

    return render(request, 'bookmodule/lab9_task3.html', {
        'publishers': publishers
    })




# Lab 9 - Task 4
def lab9_task4(request):
    publishers = Publisher.objects.annotate(
        avg_price=Avg('book__price'),
        min_price=Min('book__price'),
        max_price=Max('book__price')
    )

    return render(request, 'bookmodule/lab9_task4.html', {
        'publishers': publishers
    })


# Lab 9 - Task 5
def lab9_task5(request):
    publishers = Publisher.objects.annotate(
        highly_rated_count=Count(
            'book', filter=Q(book__rating__gte=4)
        )
    )

    for publisher in publishers:
        publisher.highly_rated_books = publisher.book_set.filter(
            rating__gte=4
        )

    return render(request, 'bookmodule/lab9_task5.html', {
        'publishers': publishers
    })


# Lab 9 - Task 6
def lab9_task6(request):
    publishers = Publisher.objects.annotate(
        book_count=Count(
            'book',
            filter=Q(
                book__price__gt=50,
                book__quantity__lt=5,
                book__quantity__gte=1
            )
        )
    )

    return render(request, 'bookmodule/lab9_task6.html', {
        'publishers': publishers
    })



# Lab 10 - Part 1 - Task 1
def lab10_listbooks(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/lab10_listbooks.html', {
        'books': books
    })


# Lab 10 - Part 1 - Task 2
def lab10_addbook(request):
    if request.method == 'POST':
        Book.objects.create(
            title=request.POST['title'],
            author=request.POST['author'],
            price=request.POST['price'],
            edition=request.POST['edition']
        )
        return redirect('/books/lab9_part1/listbooks')

    return render(request, 'bookmodule/lab10_addbook.html')


# Lab 10 - Part 1 - Task 3
def lab10_editbook(request, id):
    book = get_object_or_404(Book, pk=id)

    if request.method == 'POST':
        book.title = request.POST['title']
        book.author = request.POST['author']
        book.price = request.POST['price']
        book.edition = request.POST['edition']
        book.save()

        return redirect('/books/lab9_part1/listbooks')

    return render(request, 'bookmodule/lab10_editbook.html', {
        'book': book
    })


# Lab 10 - Part 1 - Task 4
def lab10_deletebook(request, id):
    book = get_object_or_404(Book, pk=id)

    if request.method == 'POST':
        book.delete()

    return redirect('/books/lab9_part1/listbooks')
# Lab 10 - Part 2



# List Books
def lab10_part2_listbooks(request):
    books = Book.objects.all()

    return render(request, 'bookmodule/lab10_part2_listbooks.html', {
        'books': books
    })


# Add Book
def lab10_part2_addbook(request):
    if request.method == 'POST':
        form = BookForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/books/lab9_part2/listbooks')
    else:
        form = BookForm()

    return render(request, 'bookmodule/lab10_part2_addbook.html', {
        'form': form
    })


# Edit Book
def lab10_part2_editbook(request, id):
    book = get_object_or_404(Book, pk=id)

    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)

        if form.is_valid():
            form.save()
            return redirect('/books/lab9_part2/listbooks')
    else:
        form = BookForm(instance=book)

    return render(request, 'bookmodule/lab10_part2_editbook.html', {
        'form': form
    })


# Delete Book
def lab10_part2_deletebook(request, id):
    book = get_object_or_404(Book, pk=id)

    if request.method == 'POST':
        book.delete()

    return redirect('/books/lab9_part2/listbooks')


# Lab 11 - Task 1
def lab11_task1(request):
    students = Student.objects.all()
    form = StudentForm()

    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(request.path)

    return render(request, 'bookmodule/lab11_task1.html', {
        'students': students,
        'form': form
    })


def lab11_edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    form = StudentForm(instance=student)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('../..')

    return render(request, 'bookmodule/lab11_form.html', {
        'form': form
    })


def lab11_delete_student(request, id):
    if request.method == 'POST':
        get_object_or_404(Student, id=id).delete()
    return redirect('../..')


# Lab 11 - Task 2
def lab11_task2(request):
    students = Student2.objects.all()
    form = Student2Form()

    if request.method == 'POST':
        form = Student2Form(request.POST)
        if form.is_valid():
            form.save()
            return redirect(request.path)

    return render(request, 'bookmodule/lab11_task2.html', {
        'students': students,
        'form': form
    })


def lab11_edit_student2(request, id):
    student = get_object_or_404(Student2, id=id)
    form = Student2Form(instance=student)

    if request.method == 'POST':
        form = Student2Form(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('../..')

    return render(request, 'bookmodule/lab11_form.html', {
        'form': form
    })


def lab11_delete_student2(request, id):
    if request.method == 'POST':
        get_object_or_404(Student2, id=id).delete()
    return redirect('../..')


# Lab 11 - Add Addresses
def lab11_add_address(request, task):
    if request.method == 'POST':
        city = request.POST.get('city', '').strip()

        if city and len(city) <= 100:
            if task == 1:
                Address.objects.get_or_create(city=city)
            elif task == 2:
                Address2.objects.get_or_create(city=city)

    return redirect('../..')


# Lab 11 - Task 3
def lab11_task3(request):
    products = Product.objects.all()
    form = ProductForm()

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect(request.path)

    return render(request, 'bookmodule/lab11_task3.html', {
        'products': products,
        'form': form
    })


def lab11_edit_product(request, id):
    product = get_object_or_404(Product, id=id)
    form = ProductForm(instance=product)

    if request.method == 'POST':
        form = ProductForm(
            request.POST, request.FILES, instance=product
        )
        if form.is_valid():
            form.save()
            return redirect('../..')

    return render(request, 'bookmodule/lab11_form.html', {
        'form': form
    })


def lab11_delete_product(request, id):
    if request.method == 'POST':
        get_object_or_404(Product, id=id).delete()
    return redirect('../..')
# Lab 12

# Task 1 - Register
def user_register(request):
    form = UserCreationForm()

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'You have successfully registered.')
            return redirect('/users/login')

        messages.error(request, 'Registration failed.')

    return render(request, 'bookmodule/register.html', {
        'form': form
    })


# Task 2 - Login
def user_login(request):
    form = AuthenticationForm(request)

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            login(request, form.get_user())
            messages.success(request, 'Login successfully.')
            return redirect('/books/lab11/task1/')

        messages.error(request, 'Invalid username or password.')

    return render(request, 'bookmodule/login.html', {
        'form': form
    })


# Task 3 - Protect Lab 11 pages
lab11_task1 = login_required(lab11_task1)
lab11_task2 = login_required(lab11_task2)
lab11_task3 = login_required(lab11_task3)

lab11_edit_student = login_required(lab11_edit_student)
lab11_delete_student = login_required(lab11_delete_student)

lab11_edit_student2 = login_required(lab11_edit_student2)
lab11_delete_student2 = login_required(lab11_delete_student2)

lab11_add_address = login_required(lab11_add_address)

lab11_edit_product = login_required(lab11_edit_product)
lab11_delete_product = login_required(lab11_delete_product)


# Task 4 - Logout
@require_POST
def user_logout(request):
    logout(request)
    messages.success(request, 'Logout successfully.')
    return redirect('/users/login')
