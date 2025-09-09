from django.db import models
 
class Article(models.Model):

	# banner = models.ImageField(upload_to="some_path")

	title = models.CharField(max_length=220, unique=True)

	author = models.CharField(max_length=60)

	date_created = models.DateTimeField(auto_now_add=True)

	date_modified = models.DateTimeField(auto_now=True)

	content = models.TextField(null=True, blank=True)

	def __str__(self):

		return self.title

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=30)
    pincode = models.CharField(max_length=30)