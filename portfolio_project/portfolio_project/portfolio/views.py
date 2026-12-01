from django.contrib import messages
from django.shortcuts import render, redirect
from .forms import ContactForm
from .models import Profile, Education, Skill, Project, Experience


def home(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Obrigada! Ita-nia mensajen haruka ona.')
            return redirect('/#contact')
    else:
        form = ContactForm()

    context = {
        'profile': Profile.objects.first(),
        'educations': Education.objects.all(),
        'skills': Skill.objects.all(),
        'projects': Project.objects.all(),
        'experiences': Experience.objects.all(),
        'form': form,
    }
    return render(request, 'portfolio/index.html', context)
