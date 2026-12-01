# Run with:  python manage.py shell < sample_data.py
from portfolio.models import Profile, Education, Skill, Project
Profile.objects.all().delete()
Profile.objects.create(full_name="Maria Jean Vanessa Gomes", title="Web Developer & Student",
    short_intro="Hello! I love building simple, beautiful websites.",
    biography="I am a student learning web development with Python and Django.",
    birth_place="Dili, Timor-Leste", email="vanessa@example.com", phone="+670 7000 0000")
Education.objects.all().delete()
Education.objects.create(institution="ESG Dili", level="Ensino Secundário", start_year=2019, end_year=2022)
Education.objects.create(institution="Universidade", level="Licenciatura - Informática", start_year=2023)
Skill.objects.all().delete()
for n, l in [("Python",80),("Django",75),("HTML",90),("CSS",85),("JavaScript",65),("MySQL",70),("PHP",50)]:
    Skill.objects.create(name=n, level=l)
Project.objects.all().delete()
Project.objects.create(name="Personal Portfolio", description="This website, built with Django and MySQL.",
    technologies="Python, Django, MySQL, Bootstrap", link="https://github.com/")
print("Sample data added!")
