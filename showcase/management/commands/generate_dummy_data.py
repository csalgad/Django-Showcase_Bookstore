from django.core.management.base import BaseCommand
from showcase.models import Author, Book, Review, UserProfile
from django.contrib.auth.models import User
from faker import Faker
import random

class Command(BaseCommand):
    help = 'Generates dummy data for the showcase application'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.WARNING('Generating dummy data...'))
        
        fake = Faker()

        # Clear existing data
        Review.objects.all().delete()
        Book.objects.all().delete()
        Author.objects.all().delete()
        User.objects.exclude(is_superuser=True).delete()

        # Create Users
        users = []
        for _ in range(20):
            user = User.objects.create_user(
                username=fake.unique.user_name(),
                email=fake.email(),
                password='password123'
            )
            users.append(user)
            # UserProfile is created automatically via signal

        # Create Authors
        authors = []
        for _ in range(10):
            author = Author.objects.create(
                name=fake.name(),
                birth_date=fake.date_of_birth(minimum_age=25, maximum_age=90),
                bio=fake.paragraph(nb_sentences=5)
            )
            authors.append(author)

        # Update User Profiles with favorite author
        for user in users:
            user.profile.bio = fake.paragraph(nb_sentences=2)
            user.profile.website = fake.url()
            user.profile.favorite_author = random.choice(authors)
            user.profile.save()

        # Create Books
        books = []
        for author in authors:
            for _ in range(random.randint(2, 6)):
                book = Book.objects.create(
                    title=fake.catch_phrase().title(),
                    author=author,
                    publication_date=fake.date_this_century(),
                    price=round(random.uniform(9.99, 59.99), 2)
                )
                books.append(book)

        # Create Reviews
        for book in books:
            for _ in range(random.randint(1, 8)):
                Review.objects.create(
                    book=book,
                    user=random.choice(users),
                    rating=random.randint(1, 5),
                    text=fake.paragraph(nb_sentences=3)
                )

        self.stdout.write(self.style.SUCCESS(f'Successfully generated dummy data! Created {len(users)} users, {len(authors)} authors, {len(books)} books, and {Review.objects.count()} reviews.'))
