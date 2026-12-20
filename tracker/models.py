from django.db import models

# Create your models here.
class Transaction(models.Model):
    TYPE_CHOICES = [
        ("Income" ,"Income"),
        ("Expense", "Expense")
    ]

    CATEGORY_CHOICES = [
        ("Food", "Food"),
        ("Travel", "Travel"),
        ("Shopping", "Shopping"),
        ("Bills", "Bills"),
        ("Salary", "Salary")
    ]

    transaction_type = models.CharField(max_length=10 , choices = TYPE_CHOICES)
    category = models.CharField(max_length=20 , choices = CATEGORY_CHOICES)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()

def __str__(self):
    return self.category