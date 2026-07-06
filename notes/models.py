from django.db import models

class Note(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    note = models.TextField()
    
    created_at = models.DateTimeField(auto_now_add=True)

    is_deleted = models.BooleanField(default=False)

    def __str__(self):
        return self.name