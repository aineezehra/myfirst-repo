from django.shortcuts import render, redirect


def profile(request):
    student = {
        "name": "ainee",
        "id": "bs4550",
        "semister": "7th semister",
        "section": "B",
        "city": "gilgit",
        "academic": "2023",
        "gender": "female",
        "religion": "islam",
        "blood": "A",
        "hobbies": ["reading", "writing"],
        "language": ["html", "css", "js"],
        "myresult": [
            {"subject": "FOP", "marks": 78, "GPA": 3.5, "Grade": ""},
            {"subject": "DLD", "marks": 70, "GPA": 3.5, "Grade": ""},
            {"subject": "OOP", "marks": 68, "GPA": 3.5, "Grade": ""},
            {"subject": "ICT", "marks": 58, "GPA": 3.5, "Grade": ""},
            {"subject": "Calculus", "marks": 48, "GPA": 3.5, "Grade": ""},
            {"subject": "English", "marks": 38, "GPA": 3.5, "Grade": ""},
        ],
    }
    return render(request, "index1.html", student)


def result(request):
    marks = [50, 30, 20, 21, 60, 70]
    total = sum(marks)                          # 251
    percentage = round((total / 600) * 100, 2)  # 41.83

    student = {
        "name": "Ainee",
        "marks": marks,
        "total": total,
        "percentage": percentage,
    }
    return render(request, "index2.html", {"student": student})


def about(request):
    return render(request, "about.html")


def contact(request):
    if request.method == "POST":
        request.session["contact"] = {
            "name": request.POST.get("name"),
            "email": request.POST.get("email"),
            "subject": request.POST.get("subject"),
            "message": request.POST.get("message"),
        }
        return redirect("/contact-result/")

    return render(request, "contact.html")

def contact_result(request):
    data = request.session.get("contact")

    if not data:
        return redirect("/contact/")

    return render(request, "contact_detail.html", data)

def form(request):
    if request.method == "POST":
        request.session["student"] = {
            "name": request.POST.get("name"),
            "email": request.POST.get("email"),
            "reg_no": request.POST.get("reg_no"),
            "program": request.POST.get("program"),
            "message": request.POST.get("message"),
        }
        return redirect("/submitted/")

    return render(request, "form.html")


def submitted(request):
    student = request.session.get("student")

    if not student:
        return redirect("/form/")

    return render(request, "submitted.html", {"student": student})

def home(request):
    info = {
        "name": "ainee",
        "department": "se",
        "uni": "kiu",
        "lan": ["html", "css", "js"],
    }
    return render(request, "index.html", info)
def newpage(request):
    return render(request, 'newpage.html')
