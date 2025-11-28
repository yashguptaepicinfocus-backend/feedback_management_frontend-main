from django.shortcuts import render

# Create your views here.


# A function to render Home Page
def home_page(request):
    return render(request, 'feedback/index.html')