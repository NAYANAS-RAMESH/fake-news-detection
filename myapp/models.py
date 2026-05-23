from django.db import models

# Create your models here.
class Login(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    type=models.CharField(max_length=100)

class Staff(models.Model):
    staff_name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    phone_number=models.BigIntegerField()
    photo=models.FileField()
    id_proof=models.CharField(max_length=100)
    pin=models.CharField(max_length=100)
    post=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    district=models.CharField(max_length=100)
    status=models.CharField(max_length=100,default="Active")
    LOGIN=models.ForeignKey(Login,on_delete=models.CASCADE)
    gender=models.CharField(max_length=100)

class User(models.Model):
    user_name=models.CharField(max_length=100)
    phone_number=models.BigIntegerField()
    email=models.CharField(max_length=100)
    photo=models.FileField()
    place=models.CharField(max_length=100)
    pin=models.CharField(max_length=100)
    post=models.CharField(max_length=100)
    district=models.CharField(max_length=100)
    LOGIN=models.ForeignKey(Login,on_delete=models.CASCADE)
    gender=models.CharField(max_length=100)

class News(models.Model):
    latitude=models.CharField(max_length=50,default="null")
    longitude=models.CharField(max_length=50,default="null")
    place=models.CharField(max_length=100)
    district=models.CharField(max_length=100)
    news_title=models.CharField(max_length=100)
    photo=models.FileField()
    date=models.DateField()
    STAFF=models.ForeignKey(Staff,on_delete=models.CASCADE)


class Work(models.Model):
    work_title=models.CharField(max_length=100)
    details=models.CharField(max_length=200)
    date=models.DateField()
    work_date=models.DateField()
    located=models.CharField(max_length=200)




class Complaint(models.Model):
    date=models.DateField()
    complaint=models.CharField(max_length=100)
    USER=models.ForeignKey(User,on_delete=models.CASCADE)
    status=models.CharField(max_length=100)
    reply=models.CharField(max_length=100)

class Detection(models.Model):
    date=models.DateField()
    detection=models.CharField(max_length=100)
    USER=models.ForeignKey(User,on_delete=models.CASCADE)
    status=models.CharField(max_length=100)
    reply=models.CharField(max_length=100)


class Assign_Work(models.Model):
    status=models.CharField(max_length=100)
    date=models.DateField()
    STAFF=models.ForeignKey(Staff,on_delete=models.CASCADE)
    WORK=models.ForeignKey(Work,on_delete=models.CASCADE)


class Post_News(models.Model):
    USER=models.ForeignKey(User,on_delete=models.CASCADE)
    news_title = models.CharField(max_length=100)
    photo=models.FileField()
    date=models.DateField()
    status=models.CharField(max_length=100)



class Comments(models.Model):
    USER=models.ForeignKey(User,on_delete=models.CASCADE)
    POSTNEWS=models.ForeignKey(Post_News,on_delete=models.CASCADE)
    comment = models.CharField(max_length=100)
    date=models.DateField()
    status=models.CharField(max_length=100)


class Feedback(models.Model):
    date=models.DateField()
    feedback=models.CharField(max_length=100)
    USER=models.ForeignKey(User,on_delete=models.CASCADE)
    rating=models.CharField(max_length=100)















