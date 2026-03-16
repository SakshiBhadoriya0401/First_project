from django.db import models
from accounts.models import User

class Job(models.Model):
    status_choice =(('open','Open'),('close','Closed')) 
    title =  models.CharField(max_length=200)
    description = models.TextField()
    budget = models.IntegerField()
    deadline = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=10,
        choices=status_choice,
        default='open'
    )
    user = models.ForeignKey(User, on_delete = models.CASCADE)
    
    def __str__(self):
        return self.title

class Application(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    )
    job = models.ForeignKey(Job, on_delete = models.CASCADE) 
    user = models.ForeignKey(User, on_delete = models.CASCADE)
    proposal_text= models.TextField()
    Expected_price= models.IntegerField(default=0)
    status= models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='pending'
    )
    created_at= models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email} - {self.job.title}"
    
