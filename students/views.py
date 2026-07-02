from django.shortcuts import render, redirect
from django.contrib.auth import logout
from .models import Student, AuditLog
from django.contrib.auth.decorators import login_required
def login_view(request):
    return render(request, 'students/login.html')
@login_required(login_url="/")
def dashboard(request):
    return render(request, 'students/dashboard.html')
def student_list(request):
    students = Student.objects.all()
    return render(request, "students/student_list.html", {"students": students})
def add_student(request):
    if request.method == "POST":
        student_id = request.POST.get("student_id")
        full_name = request.POST.get("full_name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        program = request.POST.get("program")

        Student.objects.create(
            student_id=student_id,
            full_name=full_name,
            email=email,
            phone=phone,
            program=program
        )
        AuditLog.objects.create(
    action="Add Student",
    details=f"Student {full_name} was added to the system."
) 

        return redirect("/students/")

    return render(request, "students/student_form.html")
def edit_student(request, id):
    student = Student.objects.get(id=id)

    old_name = student.full_name
    old_program = student.program
    old_email = student.email
    old_phone = student.phone
    old_student_id = student.student_id

    if request.method == "POST":
        student.student_id = request.POST.get("student_id")
        student.full_name = request.POST.get("full_name")
        student.email = request.POST.get("email")
        student.phone = request.POST.get("phone")
        student.program = request.POST.get("program")

        student.save()

        changes = []

        if old_name != student.full_name:
            changes.append(f"Name: {old_name} → {student.full_name}")

        if old_program != student.program:
            changes.append(f"Program: {old_program} → {student.program}")

        if old_email != student.email:
            changes.append(f"Email: {old_email} → {student.email}")

        if old_phone != student.phone:
            changes.append(f"Phone: {old_phone} → {student.phone}")

        if old_student_id != student.student_id:
            changes.append(f"Student ID: {old_student_id} → {student.student_id}")

        details = "; ".join(changes) if changes else "No changes"

        AuditLog.objects.create(
            action="Edit Student",
            details=details
        )

        return redirect("/students/")

    return render(request, "students/student_form.html", {"student": student})
def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect("/students/") 
def otp_verify(request):
    if request.method == "POST":
        otp = request.POST.get("otp")

        if otp == "123456":
            return redirect("/dashboard/")
        else:
            return render(request, "students/otp.html", {"error": "Invalid OTP"})

    return render(request, "students/otp.html")
def audit_logs(request):
    logs = AuditLog.objects.all().order_by("-timestamp")
    return render(request, "students/audit_logs.html", {"logs": logs})
def logout_view(request):
    logout(request)
    return redirect("/")