from django.shortcuts import render,redirect
from .models import Teacher

# Create your views here.
def teacher_list(request):
    #get All data from Teacher(model)
    teacher = Teacher.objects.all()
    #we disply data in index.html, so here we pass second paramter
    return render(request,"index.html", {"allteachers":teacher})

def add_teacher(request):
    if request.method == "POST":
        name = request.POST.get('name')
        subject = request.POST.get('subject')
        email = request.POST.get('email')
        contact = request.POST.get('contact')
        image = request.FILES.get('image')

        #Teacher is Model
        teacher = Teacher(
            name = name,
            subject = subject,
            email = email,
            contact = contact,
            image = image if image else None
        )
        teacher.save()
        return redirect('all-teachers')
    return render(request,'index.html')

def update_teacher(request,id):
    if request.method == "POST":
        name = request.POST.get('name')
        subject = request.POST.get('subject')
        email = request.POST.get('email')
        contact = request.POST.get('contact')
        image = request.FILES.get('image')

        #Teacher is Model
        teacher = Teacher(
            id = id,
            name = name,
            subject = subject,
            email = email,
            contact = contact,
            image = image if image else None
        )
        teacher.save()
        return redirect('all-teachers')
    return render(request,'index.html',{'teachers':teacher})

def delete_teacher(request,id):
    teacher = Teacher.objects.filter(id=id)
    teacher.delete()

    return redirect('all-teachers')