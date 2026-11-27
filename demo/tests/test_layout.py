from django.contrib.auth.models import User
from django.test import TestCase

from library.models import Author, Book


class AppShellTests(TestCase):
    def setUp(self):
        self.client.force_login(User.objects.create_superuser("a", "", "a"))
        self.book = Book.objects.create(title="T", slug="t", genre="novel", author=Author.objects.create(name="A"))

    def test_sidebar_on_every_page_including_home(self):
        for url in ("/admin/", "/admin/library/", "/admin/library/book/", f"/admin/library/book/{self.book.pk}/change/"):
            self.assertContains(self.client.get(url), 'id="nav-sidebar"', msg_prefix=url)

    def test_ids_used_by_django_scripts_are_kept(self):
        html = self.client.get("/admin/library/book/").content.decode()
        for marker in ('id="changelist"', 'id="changelist-form"', 'id="toolbar"', 'id="changelist-filter"',
                       'id="nav-filter"', 'id="toggle-nav-sidebar"', 'class="actions"', 'id="action-toggle"'):
            self.assertIn(marker, html)

    def test_filters_live_in_a_popover(self):
        html = self.client.get("/admin/library/book/?genre__exact=novel").content.decode()
        self.assertIn('popovertarget="hg-filter-panel"', html)
        self.assertIn('id="hg-filter-panel" popover', html)
        self.assertIn("hg-clear", html)

    def test_user_block_overrides_still_apply(self):
        # A project template extending admin/base_site.html must still be able to replace our blocks.
        self.assertContains(self.client.get("/admin/"), 'class="hg-avatar"')
        self.assertContains(self.client.get("/admin/"), 'popovertarget="hg-user-menu"')
        self.assertContains(self.client.get("/admin/"), 'id="logout-form"')
        self.assertNotContains(self.client.get("/admin/"), "Welcome,")


class LoggedOutTests(TestCase):
    def test_logged_out_is_a_login_style_card(self):
        self.client.force_login(User.objects.create_superuser("b", "", "b"))
        response = self.client.post("/admin/logout/")
        self.assertEqual(response.status_code, 200)
        html = response.content.decode()
        self.assertIn("login logged-out", html)
        self.assertIn("Log in again", html)
        self.assertNotIn('id="nav-sidebar"', html)
