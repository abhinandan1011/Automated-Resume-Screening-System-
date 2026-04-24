from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

from .utils import extract_text_from_pdf, clean_text, calculate_similarity

from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import ResumeUploadSerializer


# ---------------- LOGIN ----------------
def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('upload')
        else:
            return render(request, 'screening/login.html', {'error': 'Invalid credentials'})

    return render(request, 'screening/login.html')


# ---------------- REGISTER ----------------
def register_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        User.objects.create_user(username=username, password=password)
        return redirect('login')

    return render(request, 'screening/register.html')


# ---------------- LOGOUT ----------------
def logout_view(request):
    logout(request)
    return redirect('login')


# ---------------- UPLOAD PAGE ----------------
@login_required
def upload(request):
    return render(request, 'screening/upload.html')


# ---------------- RESULTS PAGE ----------------
@login_required
def results_view(request):
    if request.method == "POST":
        job_description = clean_text(request.POST.get("job_description", ""))
        resumes = request.FILES.getlist("resumes")

        results = []

        for resume in resumes:
            text = extract_text_from_pdf(resume)
            text = clean_text(text)
            score = calculate_similarity(job_description, text)

            results.append({
                "filename": resume.name,
                "score": round(score, 2)
            })

        results.sort(key=lambda x: x["score"], reverse=True)

        return render(request, "screening/results.html", {"results": results})

    return redirect('upload')


# ---------------- API VIEW ----------------
class ResumeScreeningAPIView(APIView):

    def post(self, request):
        serializer = ResumeUploadSerializer(data=request.data)

        if serializer.is_valid():
            job_description = clean_text(serializer.validated_data['job_description'])
            resumes = serializer.validated_data['resumes']

            results = []

            for resume in resumes:
                resume_text = extract_text_from_pdf(resume)
                resume_text = clean_text(resume_text)
                score = calculate_similarity(job_description, resume_text)

                results.append({
                    'filename': resume.name,
                    'score': round(score, 2)
                })

            results.sort(key=lambda x: x['score'], reverse=True)

            return Response({'candidates': results})

        return Response(serializer.errors, status=400)
