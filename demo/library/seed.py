"""Demo data: python manage.py shell -c "import library.seed" """
from django.contrib.auth.models import User
from django.utils import timezone

from library.models import Author, Book, Tag

User.objects.filter(username="admin").exists() or User.objects.create_superuser("admin", "", "admin")
tags = [Tag.objects.get_or_create(name=n)[0] for n in ("classic", "signed", "new")]
for a in range(6):
    author, _ = Author.objects.get_or_create(name=f"Author {a + 1}", defaults={"email": f"a{a}@example.com"})
    for b in range(8):
        book, made = Book.objects.get_or_create(
            title=f"Book {a + 1}-{b + 1}", slug=f"book-{a + 1}-{b + 1}", author=author,
            defaults={"genre": Book.GENRES[b % 3][0], "price": 9 + b, "in_stock": b % 4 != 0,
                      "published": timezone.now() - timezone.timedelta(days=40 * (a + b))},
        )
        if made:
            book.tags.add(tags[b % 3])
