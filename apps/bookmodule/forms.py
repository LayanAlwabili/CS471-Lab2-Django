from django import forms
from .models import Book
from .models import Student, Address, Student2, Address2, Product


# Lab 10 - Part 2
class BookForm(forms.ModelForm):
    price = forms.FloatField(min_value=0)
    edition = forms.IntegerField(min_value=1, max_value=32767)

    class Meta:
        model = Book
        fields = ['title', 'author', 'price', 'edition']

# Lab 11 - Task 1
class StudentForm(forms.ModelForm):
    address = forms.ModelChoiceField(
        queryset=Address.objects.all()
    )

    class Meta:
        model = Student
        fields = ['name', 'age', 'address']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['address'].label_from_instance = lambda obj: obj.city


# Lab 11 - Task 2
class Student2Form(forms.ModelForm):
    addresses = forms.ModelMultipleChoiceField(
        queryset=Address2.objects.all(),
        widget=forms.CheckboxSelectMultiple
    )

    class Meta:
        model = Student2
        fields = ['name', 'age', 'addresses']


# Lab 11 - Task 3
class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'image']