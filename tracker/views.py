from django.shortcuts import render , redirect
from .models import Transaction 

def home (request):
    transactions = Transaction.objects.all()

    income = 0
    expense = 0

    for t in transactions :
        if t.transaction_type == 'Income':
            income += t.amount
        else:
            expense += t.amount

    balance = income - expense
    context = {
        'transactions' : transactions,
        'income' : income,
        'balance' : balance,
        'expense' : expense
    }
    return render(request,'home.html' , context)

def add_transaction(request):
    if request.method == "POST":
        transaction_type = request.POST['type']
        category = request.POST['category']
        amount = request.POST['amount']
        date  =request.POST['date']

        Transaction.objects.create(
            transaction_type = transaction_type,
            category = category,
            amount = amount,
            date = date
        )
        return redirect('home')
    return render (request , 'add_transaction.html')
def delete_transaction(request,id):
    transactions = Transaction.objects.get(id=id)
        # get():- searches the specific data from the Transaction Table
    transactions.delete()
    return redirect('home')

def filter_category(request):
    category= request.GET.get('category')
    transactions =Transaction.objects.filter(category = category)
    return render(request,'filter.html',{'transactions' : transactions})
