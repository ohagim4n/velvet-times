from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Cart_add, Watch


class AuthRequiredRedirectTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="testuser", password="password123")
        self.watch = Watch.objects.create(catogary="latest", watch_name="TestWatch", watch_price=1000, watch_img="Watch/test.jpg")

    def test_anonymous_redirects_to_login(self):
        protected_urls = [
            reverse("cart"),
            reverse("profile"),
            reverse("profileform"),
            reverse("order_page"),
            reverse("add_cart", args=[self.watch.id]),
            reverse("del_cart", args=[1]),
            reverse("increment", args=[1]),
            reverse("decrement", args=[1]),
            reverse("order", args=[1]),
        ]
        login_url = reverse("login")
        for url in protected_urls:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 302)
            self.assertTrue(response.url.startswith(f"{login_url}?next="))

    def test_authenticated_cart_and_profile(self):
        self.client.login(username="testuser", password="password123")
        cart_response = self.client.get(reverse("cart"))
        self.assertEqual(cart_response.status_code, 200)

        profile_response = self.client.get(reverse("profile"))
        self.assertEqual(profile_response.status_code, 200)

        Cart_add.objects.create(cart_product=self.watch, user=self.user, quantity=2, price=2000)
        cart_with_item = self.client.get(reverse("cart"))
        self.assertEqual(cart_with_item.status_code, 200)
        self.assertEqual(cart_with_item.context["total"], 2000)

    def test_login_redirects_to_next(self):
        response = self.client.post(
            f"{reverse('login')}?next={reverse('cart')}",
            {"username": "testuser", "password": "password123"},
        )
        self.assertRedirects(response, reverse("cart"))

    def test_all_pages_render_without_errors(self):
        public_pages = [
            reverse("home"),
            reverse("latest"),
            reverse("search"),
            reverse("login"),
            reverse("user_reg"),
        ]
        for url in public_pages:
            res = self.client.get(url)
            self.assertEqual(res.status_code, 200)
            self.assertNotContains(res, "127.0.0.1:8000")

        search_res = self.client.post(reverse("search"), {"search": "TestWatch"})
        self.assertEqual(search_res.status_code, 200)
        self.assertContains(search_res, self.watch.watch_img.url)

        self.client.login(username="testuser", password="password123")
        auth_pages = [
            reverse("cart"),
            reverse("profile"),
            reverse("profileform"),
            reverse("order_page"),
        ]
        for url in auth_pages:
            res = self.client.get(url)
            self.assertEqual(res.status_code, 200)
            self.assertContains(res, "/static/css/style.css")
            self.assertNotContains(res, "127.0.0.1:8000")

        add_res = self.client.post(reverse("add_cart", args=[self.watch.id]))
        self.assertRedirects(add_res, reverse("cart"))
        cart_res = self.client.get(reverse("cart"))
        self.assertContains(cart_res, self.watch.watch_img.url)
