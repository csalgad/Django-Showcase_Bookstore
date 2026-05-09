from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView
from django.db.models import F, Q, Count, Subquery, OuterRef, Avg
from .models import Book, Review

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
