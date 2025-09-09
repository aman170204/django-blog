from django.shortcuts import render, redirect

from .models import Article
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.models import User

def create_new_article(request):

	if request.method=="POST":

		q = Article.objects.create(

			title=request.POST['title'], 

			author=request.POST['author'], 

			content=request.POST['conteht'],

			)

		q.save()

		return redirect('/')

	return render(request, 'blog/create.html', {})
 
def read_all_articles(request):

	return render(request, 'blog/blogs.html', {})
 
def read_article_details(request, id):

	return render(request, 'blog/blog-details.html', {})



def signin(request):

	if request.method=="POST":

		username = request.POST['username']

		password = request.POST['password']

		user = authenticate(username=username, password=password)

		if user: 

			login(request, user)

			return redirect('/')

		else:

			return redirect('/signin/')

	return render(request, 'signin.html', {})

def signout(request):
	logout(request)
	return redirect('/signin/')


def signup(request):
	if request.method=="POST":
		new_user = User.objects.create_user(
			first_name=request.POST['first_name'],
			last_name=request.POST['first_name'],
			email=request.POST['email'],
			username=request.POST['username'],
			password=request.POST['password'],
			)
		new_user.save()
		return redirect('/signin/')
	return render(request, 'signup.html', {})
 
from django.shortcuts import render

def signup(request):
    return render(request, 'signup.html')

 

 