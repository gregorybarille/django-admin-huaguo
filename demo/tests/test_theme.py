from django.contrib.auth.models import User
from django.core.exceptions import ImproperlyConfigured
from django.test import SimpleTestCase, TestCase, override_settings

from admin_huaguo.templatetags.huaguo import build_css


class BuildCssTests(SimpleTestCase):
    def test_scopes(self):
        css = build_css({"radius": "4px", "light": {"primary": "#fff"}, "dark": {"primary": "#000"}})
        self.assertIn("html:root,html:root[data-theme]{--radius:4px;}", css)
        self.assertIn('html:root[data-theme="light"]{--primary:#fff;}', css)
        self.assertIn("@media (prefers-color-scheme:dark){html:root{--primary:#000;}}", css)

    def test_empty(self):
        self.assertEqual(build_css({"extra_css": ["a.css"]}), "")

    def test_rejects_bad_tokens(self):
        for bad in ({"Bad Name": "1px"}, {"radius": "1px;} body{display:none"}, {"x": "</style>"}):
            with self.assertRaises(ImproperlyConfigured):
                build_css(bad)


class AdminPageTests(TestCase):
    def setUp(self):
        self.client.force_login(User.objects.create_superuser("a", "", "a"))

    def test_theme_loads_after_django_css(self):
        html = self.client.get("/admin/").content.decode()
        self.assertLess(html.index("admin/css/responsive.css"), html.index("admin_huaguo/theme.css"))
        self.assertNotIn("<style", html)

    @override_settings(ADMIN_HUAGUO={"primary": "#ffd6e0", "extra_css": ["mine.css"]})
    def test_setting_is_rendered(self):
        html = self.client.get("/admin/").content.decode()
        self.assertIn("<style>html:root,html:root[data-theme]{--primary:#ffd6e0;}</style>", html)
        self.assertLess(html.index("admin_huaguo/theme.css"), html.index("/static/mine.css"))

    def test_main_pages_render(self):
        for url in ("/admin/library/book/", "/admin/library/book/add/", "/admin/library/author/add/"):
            self.assertEqual(self.client.get(url).status_code, 200, url)


    @override_settings(ADMIN_HUAGUO={"extra_css": "mine.css"})
    def test_extra_css_string_is_rejected(self):
        with self.assertRaises(ImproperlyConfigured):
            self.client.get("/admin/")


class NonceTests(SimpleTestCase):
    def test_nonce_tag(self):
        from admin_huaguo.templatetags.huaguo import huaguo_nonce

        self.assertEqual(huaguo_nonce({"csp_nonce": "abc"}), ' nonce="abc"')
        self.assertEqual(huaguo_nonce({}), "")

    @override_settings(ADMIN_HUAGUO={"primary": "#fff", "extra_css": ["mine.css"]})
    def test_head_tags_carry_the_nonce(self):
        from admin_huaguo.templatetags.huaguo import huaguo_head

        html = huaguo_head({"csp_nonce": "abc"})
        self.assertEqual(html.count(' nonce="abc"'), 3)  # theme link, <style>, extra link
