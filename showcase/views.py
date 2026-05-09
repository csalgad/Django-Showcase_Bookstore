from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, TemplateView
from django.db.models import F, Q, Count, Subquery, OuterRef, Avg
from .models import Book, Review, Order
from .forms import CheckoutForm

class ShowcaseHomeView(ListView):
    """
    Demonstrates popular Class-Based Views (CBVs) and advanced ORM features.
    """
    model = Book
    template_name = 'showcase/home.html'
    context_object_name = 'books'

    def get_queryset(self):
        # Showcase Feature: Subquery
        # Fetching the latest review text for each book efficiently
        latest_review = Review.objects.filter(
            book=OuterRef('pk')
        ).order_by('-created_at').values('text')[:1]

        # Showcase Feature: select_related & prefetch_related
        # Prevents N+1 queries when accessing book.author and book.reviews
        queryset = Book.objects.select_related('author').prefetch_related('reviews').annotate(
            review_count=Count('reviews'),
            avg_rating=Avg('reviews__rating'),
            latest_review_text=Subquery(latest_review)
        )

        # Showcase Feature: Q() objects
        # Allows complex queries with OR logic.
        search_query = self.request.GET.get('q', '')
        if search_query:
            queryset = queryset.filter(
                Q(title__icontains=search_query) | Q(author__name__icontains=search_query)
            )

        return queryset.order_by('-publication_date')

def book_detail(request, pk):
    """
    Demonstrates F() expressions for race-condition-free updates.
    """
    # Showcase Feature: F() expressions
    # Updating a field based on its current value in the database, avoiding race conditions
    Book.objects.filter(pk=pk).update(view_count=F('view_count') + 1)
    
    # Fetch the object, pre-fetching the author to prevent N+1 query in the template
    book = get_object_or_404(Book.objects.select_related('author'), pk=pk)
    
    return render(request, 'showcase/book_detail.html', {'book': book})

class LandingPageView(TemplateView):
    template_name = 'showcase/landing.html'

class AboutPageView(TemplateView):
    template_name = 'showcase/about.html'

def checkout(request, pk):
    book = get_object_or_404(Book, pk=pk)
    
    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            shipping_option = form.cleaned_data['shipping_option']
            
            # Calculate shipping cost
            shipping_cost = 5.00
            if shipping_option == 'EXP':
                shipping_cost = 15.00
            elif shipping_option == 'ON':
                shipping_cost = 25.00
                
            total_price = float(book.price) + shipping_cost
            
            # Create order
            order = Order.objects.create(
                book=book,
                user=request.user if request.user.is_authenticated else None,
                shipping_option=shipping_option,
                total_price=total_price,
                status='Processed'
            )
            
            # In a real app we'd process the CC here. Since it's mock, we just succeed.
            return redirect('showcase:order_success')
    else:
        form = CheckoutForm()
        
    return render(request, 'showcase/checkout.html', {'book': book, 'form': form})

def order_success(request):
    return render(request, 'showcase/order_success.html')
