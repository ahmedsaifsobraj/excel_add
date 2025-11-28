from django.http import HttpResponse
from django.shortcuts import render,redirect
from .import models
import pandas as pd
def user_form(req):
    return render(req,"main.html")
def add_excel(req):
   
    excel_file = req.FILES.get('excel_file')
   
    Customer1 = models.Customer(excel_file=excel_file)
    Customer1.save()
    return redirect("show-excel")

def display_excel(req):
    customer = models.Customer.objects.last()  
    df = pd.read_excel(customer.excel_file.path)
    excel_data = df.to_dict(orient='records')
    return render(req, "display.html", {"data": excel_data})