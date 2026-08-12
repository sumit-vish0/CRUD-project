from django.db import models

COURSE =[
    ('PFS','Python Full Stack'),
    ('JFS','Java Full Stack'),
    ('MERN','MERN Stack'),
    ('DS','Data Science'),
    ('DA','Data Analyst')
]

class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_no = models.IntegerField(null=False , unique=True, help_text='Roll no must be in integer')
    obtained_marks = models.FloatField(verbose_name='Marks')
    address = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    course = models.CharField(max_length=50 , choices=COURSE ,null=True)

    def __str__(self):
        return self.name


#python manage.py makemigrations -> cretae migration file
#python manage.py migrate -> storing the file 
#python manage.py sqlmigrate appname migration_serial_no -> to get query
#python manage.py createsuperuser -> create admin to controll or performs actions
#python manage.py shell -> opening the interconnecting shell for perform the crud operation
#python manage.py shell -v -> to check the models are connnect or not 

