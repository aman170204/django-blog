from django.urls import path, include

from .views import *
 
urlpatterns = [

    path('blogs/', read_all_articles, name="blogs"),

    path('blog/<int:id>/', read_article_details, name="blog_details"),

    path('create-blog/', create_new_article, name="create_blog"),
    
]
'''
    #below are used from login logout class
 urlpatterns = [
    path('', index),
    path('api/', include(router.urls)),
    path('signin/', signin, name="signin"),
    path('logout/', signout),
]
'''