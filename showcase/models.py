from django.db import models
from django.contrib.auth.models import User
from django.utils.functional import cached_property

class Author(models.Model):
    name = models.CharField(max_length=100)
    birth_date = models.DateField(null=True, blank=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')
    publication_date = models.DateField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    view_count = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title

    @cached_property
    def average_rating(self):
        # Demonstrates @cached_property: the result is cached on the instance level
        # so multiple accesses within the same request don't hit the DB repeatedly.
        reviews = self.reviews.all()
        if not reviews:
            return 0
        return sum(review.rating for review in reviews) / len(reviews)

class Review(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews')
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Review for {self.book.title} by {self.user.username}'

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(blank=True)
    website = models.URLField(blank=True)
    favorite_author = models.ForeignKey(Author, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f'{self.user.username} Profile'

class Order(models.Model):
    SHIPPING_CHOICES = [
        ('STD', 'Standard Shipping ($5.00)'),
        ('EXP', 'Express Shipping ($15.00)'),
        ('ON', 'Overnight Shipping ($25.00)'),
    ]
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='orders')
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='orders')
    shipping_option = models.CharField(max_length=3, choices=SHIPPING_CHOICES, default='STD')
    total_price = models.DecimalField(max_digits=8, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='Processed')

    def __str__(self):
        return f"Order #{self.pk} - {self.book.title}"
