from django.shortcuts import render

# Create your views here.
def studenthome(request):
    return render(request,'student/studentbase.html')