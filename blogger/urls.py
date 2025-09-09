from django.contrib import admin
from django.urls import path, include
 
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('blog.urls')),
    #path('', index),
    #path('api/', include(router.urls)),
    #path('signin/',  name="signin"),
    #path('logout/', signout),
    path('signup/', signup),

]