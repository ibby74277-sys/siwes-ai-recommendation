from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import StudentProfile, JobListing

@login_required
def dashboard(request):
    try:
        profile = StudentProfile.objects.get(user=request.user)
    except StudentProfile.DoesNotExist:
        return render(request, 'dashboard.html', {'error': 'Complete your profile in Admin first.'})

    student_skills = set(s.strip().lower() for s in profile.skills.split(','))
    jobs = JobListing.objects.all()
    matches = []

    for job in jobs:
        if not job.itf_approved or job.location.lower() != profile.location_pref.lower():
            continue
        job_skills = set(s.strip().lower() for s in job.required_skills.split(','))
        matched = student_skills & job_skills
        score = round(len(matched) / len(job_skills) * 100) if job_skills else 0
        matches.append({'job': job, 'score': score, 'matched': list(matched), 'missing': list(job_skills - student_skills)})

    matches.sort(key=lambda x: x['score'], reverse=True)
    return render(request, 'dashboard.html', {'profile': profile, 'matches': matches})