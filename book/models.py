from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class Comment(models.Model):
    author = models.CharField(max_length=100)
    text = models.TextField()

    def __str__(self):
        return self.author

class Book(models.Model):
    name = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE, null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='books')
    
    def __str__(self):
        return self.name
    
    