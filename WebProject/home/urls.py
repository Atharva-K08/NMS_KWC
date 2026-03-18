
from django.urls import path
from .views import blog_us, home_page, login_page, registration_page, products_page, contact_us,  about_us, blog_us, logoutBtn, moneypshop, Ixorx, garden, winter


urlpatterns = [
    path('', home_page, name="home_page"),
    path('login/', login_page, name="login_page"),
    path('logout/', logoutBtn, name="logout"),
    path('registration/', registration_page, name="registration_page"),
    path('products/', products_page, name="products_page"),
    path('contact/', contact_us, name="contact_us"),

    path('about/', about_us, name="about_us"),
    path('blog/', blog_us, name="blog_us"),

    path('shop/', moneypshop, name="moneypshop"),
    path('Ixora/', Ixorx, name="Ixora"),
    path('garden/', garden, name="garden"),
    path('winter/', winter, name="winter"),
]
