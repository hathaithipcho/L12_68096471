from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Person


def index(request):
    persons = Person.objects.all()
    return render(request, 'index.html', {'persons': persons})


def form(request):
    if request.method == "POST":
        # รับข้อมูลจากฟอร์ม
        name = request.POST.get("name", "").strip()
        age  = request.POST.get("age",  "").strip()

        # ตรวจสอบว่ากรอกข้อมูลครบ
        if not name or not age:
            return render(request, "form.html", {"error": "กรุณากรอกข้อมูลให้ครบทุกช่อง"})

        # ตรวจสอบว่า age เป็นตัวเลข
        if not age.isdigit():
            return render(request, "form.html", {"error": "อายุต้องเป็นตัวเลขเท่านั้น"})

        # บันทึกข้อมูลลงฐานข้อมูล
        Person.objects.create(
            name=name,
            age=int(age)
        )

        # เปลี่ยนเส้นทางไปหน้าแรก
        return redirect("/")
    else:
        # แสดงฟอร์ม
        return render(request, "form.html")


def edit(request, person_id):
    person = Person.objects.get(id=person_id)
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        age  = request.POST.get("age",  "").strip()

        if not name or not age:
            return render(request, 'edit.html', {'person': person, 'error': 'กรุณากรอกข้อมูลให้ครบทุกช่อง'})

        if not age.isdigit():
            return render(request, 'edit.html', {'person': person, 'error': 'อายุต้องเป็นตัวเลขเท่านั้น'})

        person.name = name
        person.age  = int(age)
        person.save()
        return redirect("/")
    return render(request, 'edit.html', {'person': person})


def delete(request, person_id):
    person = Person.objects.get(id=person_id)
    person.delete()
    return redirect("/")