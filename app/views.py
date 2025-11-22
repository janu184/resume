from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from app.models import Profile
import pdfkit
# Create your views here.
def accept(request):
    if request.method=="POST":
        name=request.POST.get("name")
        email=request.POST.get("email")
        phone=request.POST.get("phone")
        about=request.POST.get("about")
        degree=request.POST.get("degree")
        university=request.POST.get("university")
        school=request.POST.get("school")
        previous_work=request.POST.get("previous_work")
        skills=request.POST.get("skills")
        profile=Profile(name=name,email=email,phone=phone,about=about,degree=degree,university=university,school=school,previous_work=previous_work,skills=skills)
        profile.save()
    return render(request,'app/accept.html')
def resume(request,id):
    user_profile=Profile.objects.get(id=id)
    template=loader.get_template('app/resume.html')
    html=template.render({'user_profile':user_profile})
    options={
        'page-size':'A4',
        'encoding':'UTF-8',
    }
    pdf=pdfkit.from_string(html,False,options=options)
    response=HttpResponse(pdf,content_type='application/pdf')
    response['Content-Disposition']='attachment;filename="resume.pdf"'
    return response
def list(request):
    profiles=Profile.objects.all()
    return render(request,'app/list.html',{'profiles':profiles})
    