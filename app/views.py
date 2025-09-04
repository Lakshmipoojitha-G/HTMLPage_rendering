from django.shortcuts import render

# Create your views here.
def loginform(request):
    return render(request,'loginform.html')

def frame(request):
    return render(request,'frame.html')

def table(request):
    return render(request,'table.html')

def timerfunctions(request):
    return render(request,'timerfunctions.html')

def table2(request):
    return render(request,'table2.html')
