

from django.db.models import Q, Count, Sum, Avg, Max, Min

from .models import Book, Student, Address
from django.shortcuts import render
from django.http import HttpResponse 
def index(request): 
    name = request.GET.get("name") or "world!"
    return render(request, "bookmodule/index.html" , {"name": name})
def index2(request, val1 = 0):    
    return HttpResponse("value1 = "+str(val1)) 
def viewbook(request, bookId): 
    # assume that we have the following books somewhere (e.g. database) 
    book1 = {'id':123, 'title':'Continuous Delivery', 'author':'J. Humble and D. Farley'} 
    book2 = {'id':456, 'title':'Secrets of Reverse Engineering', 'author':'E. Eilam'} 
    targetBook = None 
    if book1['id'] == bookId: targetBook = book1 
    if book2['id'] == bookId: targetBook = book2 
    context = {'book':targetBook} # book is the variable name accessible by the template 
    return render(request, 'bookmodule/show.html', context)
def index(request): 
    return render(request, "bookmodule/index.html") 
def list_books(request): 
    return render(request, "bookmodule/list_books.html")

def viewbook(request, bookId): 
    return render(request, 'bookmodule/one_book.html') 
def aboutus(request): 
    return render(request, 'bookmodule/aboutus.html')


def lab5(request):  
    return render(request, 'books/lab5.html', {})

def __getBooksList(): 
   book1 = {'id':12344321, 'title':'Continuous Delivery', 'author':'J.Humble and D. Farley'} 
   book2 = {'id':56788765,'title':'Reversing: Secrets of Reverse Engineering', 'author':'E. Eilam'} 
   book3 = {'id':43211234, 'title':'The Hundred-Page Machine Learning Book', 'author':'Andriy Burkov'} 
   return [book1, book2, book3] 

def search_books(request):
    if request.method == "POST":
        string = request.POST.get('keyword').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')
        # now filter
        books = __getBooksList()
        newBooks = []
        for item in books:
            contained = False
            if isTitle and string in item['title'].lower(): contained = True
            if not contained and isAuthor and string in item['author'].lower():contained = True
            
            if contained: newBooks.append(item)
        return render(request, 'books/bookList.html', {'books': newBooks})

    return render(request, 'books/search.html')
def simple_query(request):
    mybooks = Book.objects.all()
    return render(request, 'books/bookList.html', {'books': mybooks})
def complex_query(request):
    mybooks = Book.objects.filter(
        author__isnull=False
    ).filter(
        title__icontains='and'
    ).filter(
        edition__gte=2
    ).exclude(
        price__lte=100
    )[:10]

    if len(mybooks) >= 1:
        return render(request, 'books/bookList.html', {'books': mybooks})
    else:
        return render(request, 'books/index.html') 


def task1(request):
    mybooks = Book.objects.filter(Q(price__lte=80))
    return render(request, 'books/lab8_list.html', {'books': mybooks, 'title': 'Task 1: Price <= 80'})
def task2(request):
    condition = Q(edition__gt=3) & (Q(title__icontains='qu') | Q(author__icontains='qu'))
    
    mybooks = Book.objects.filter(condition)
    
    
    return render(request, 'books/lab8_list.html', {'books': mybooks, 'title': 'Task 2: Edition > 3 and (Title or Author contains "qu")'})

def task3(request):
    
    condition = ~Q(edition__gt=3) & ~Q(title__icontains='qu') & ~Q(author__icontains='qu')
    
    mybooks = Book.objects.filter(condition)
    
    
    return render(request, 'books/lab8_list.html', {'books': mybooks, 'title': 'Task 3: Opposite to Task 2 (Using ~ Operator)'})

def task4(request):
    
    mybooks = Book.objects.order_by('title')
    
    
    return render(request, 'books/lab8_list.html', {'books': mybooks, 'title': 'Task 4: All Books Ordered by Title'})



def task5(request):
    
    res = Book.objects.aggregate(
        count=Count('id'),
        total=Sum('price'),
        avg=Avg('price'),
        max=Max('price'),
        min=Min('price')
    )
    

    return render(request, 'books/stats.html', {'stats': res})

def task7(request):
    
    
    cities = Address.objects.annotate(num_students=Count('student'))
    return render(request, 'books/city_stats.html', {'cities': cities})