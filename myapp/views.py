import base64
import random
import smtplib
from datetime import datetime

from django.contrib.auth import login
from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect
from myapp.models import *


# Create your views here.


# admin
def login_get(request):
    return render(request,'loginindex.html')

def login_post(request):
    user_name = request.POST['textfield']
    password = request.POST['textfield2']
    lg1=Login.objects.filter(username=user_name,password=password)
    if lg1.exists():
        lg2=Login.objects.get(username=user_name,password=password)
        request.session['lid']=lg2.id
        if lg2.type=="admin":
            return HttpResponse("<script>alert('admin login success');window.location='/myapp/home_get/'</script>")
        elif lg2.type=="staff":
             return HttpResponse("<script>alert('staff login success');window.location='/myapp/staffhome_get/'</script>")
        else:
            return HttpResponse("<script>alert('user not found');window.location='/myapp/login_get/'</script>")
    else:
        return HttpResponse("<script>alert('user not found');window.location='/myapp/login_get/'</script>")


def adminhome_get(request):
    return render(request,'admin/adminhome.html')

def staffhome_get(request):
    return render(request,'staff/staffhome.html')

def userhome_get(request):
    return render(request,'user/userhome.html')


def assign_work(request,id):
    request.session['aid']=id
    data=Staff.objects.all()
    return render(request,'admin/assign work.html',{'data':data})

def assign_work_post(request):
    reporter=request.POST['reporter']
    obj=Assign_Work()
    obj.status="Assigned"
    obj.date=datetime.now().today()
    obj.STAFF_id=reporter
    obj.WORK_id=request.session['aid']
    obj.save()
    return redirect('/myapp/view_assign_work/')


def view_assign_work(request):
    d=Assign_Work.objects.all()
    return render(request,'admin/view assign work.html',{'data':d})
def Manage_addwork_get(request):
    return render(request, 'admin/add_work.html')


def add_work_post(request):
    work_title = request.POST.get('work_title')
    details = request.POST.get('details')
    date = datetime.now().today()
    work_date = request.POST.get('work_date')
    located = request.POST.get('located')

    Work.objects.create(
        work_title=work_title,
        details=details,
        date=date,
        work_date=work_date,
        located=located
    )

    return redirect('/myapp/work_view_get/')  # redirect back or list page




def work_view_get(request):
    data = Work.objects.all()
    return render(request, 'admin/view work.html', {'data': data})



def view_work_post(request):
    from_date = request.POST.get('from_date')
    to_date = request.POST.get('to_date')

    data = Work.objects.filter(date__range=[from_date, to_date])
    return render(request, 'admin/view work.html', {'data': data})





def edit_work_get(request,id):
    request.session['wid']=id
    res=Work.objects.get(id=id)
    return render(request, 'admin/edit work.html',{'data':res})


def edit_work_post(request):
    work_title = request.POST.get('work_title')
    details = request.POST.get('details')
    work_date = request.POST.get('work_date')
    located = request.POST.get('located')
    obj=Work.objects.get(id=request.session['wid'])
    obj.work_title=work_title
    obj.details=details
    obj.work_date=work_date
    obj.located=located
    obj.date=datetime.now().today()
    obj.save()
    return redirect('/myapp/work_view_get/')  # redirect back or list page

def delete_work(request,id):
    Work.objects.get(id=id).delete()
    return redirect('/myapp/work_view_get/')


def delete_assign_work(request,id):
    Assign_Work.objects.get(id=id).delete()
    return redirect('/myapp/view_assign_work/')





def article_views_get(request,id):
    data = Article.objects.filter(NEWS_id=id)
    return render(request, 'admin/article views - Copy.html', {'data': data})

def article_view_post(request):
    search=request.POST['search']
    # data=Article.objects.filter(=(,))
    return render(request,'admin/article views - Copy.html')

def edit_staff_get(request,id):
    vd=Staff.objects.get(id=id)
    return render(request,'admin/EDIT STAFF - Copy.html',{'data':vd})

def edit_staff_post(request):
    name = request.POST['textfield']
    phone_number = request.POST['textfield7']
    email = request.POST['textfield2']
    pin = request.POST['textfield3']
    post = request.POST['textfield4']
    place = request.POST['textfield5']
    district = request.POST['textfield6']
    gender = request.POST['RadioGroup1']
    id = request.POST['id']




    vl=Staff.objects.get(id=id)

    if 'fileField' in request.FILES:
        photo = request.FILES['fileField']
        if photo!="":
            # ff = FileSystemStorage()
            # date = datetime.now().strftime('%Y%m%d%H%M%S') + '-1.jpg'
            # ff.save(date, photo)
            # path = ff.url(date)
            vl.photo = photo
            vl.save()

    if 'fileField2' in request.FILES:
        id_proof = request.FILES['fileField2']
        if id_proof!="":
            # dd = FileSystemStorage()
            # date1 = datetime.now().strftime('%Y%m%d%H%M%S') + '-2.jpg'
            # dd.save(date1, id_proof)
            # path1 = dd.url(date1)
            vl.id_proof = id_proof
            vl.save()

    vl.staff_name = name
    vl.phone_number = phone_number
    vl.email = email
    vl.pin = pin
    vl.post = post
    vl.place = place
    vl.district = district
    vl.gender = gender
    vl.save()

    return HttpResponse("<script>alert('edited Succesfully');window.location='/myapp/staff_view_get/'</script>")




def Manage_addstaff_get(request):
    return render(request,'admin/Manage(Add Staff) - Copy.html')

def Manage_addstaff_post(request):
    name = request.POST['textfield']
    phone_number = request.POST['textfield7']
    email = request.POST['textfield2']
    photo = request.FILES['fileField']
    id_proof = request.FILES['fileField2']
    pin = request.POST['textfield3']
    post = request.POST['textfield4']
    place = request.POST['textfield5']
    district = request.POST['textfield6']
    gender = request.POST['RadioGroup1']

    l = Login()
    l.username=email
    import random
    psw = random.randint(0000,9999)
    l.password=psw
    l.type='staff'
    l.save()


    ff=FileSystemStorage()
    date=datetime.now().strftime('%Y%m%d%H%M%S')+'.jpg'
    ff.save(date,photo)
    path=ff.url(date)


    dd = FileSystemStorage()
    id = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
    dd.save(date, id_proof)
    path1 = dd.url(date)

    vg = Staff()
    vg.staff_name = name
    vg.phone_number = phone_number
    vg.email = email
    vg.photo = photo
    vg.id_proof = id_proof
    vg.pin = pin
    vg.post = post
    vg.place = place
    vg.district = district
    vg.gender = gender
    vg.LOGIN=l
    vg.save()

    return HttpResponse("<script>alert('Added Succesfully');window.location='/myapp/staff_view_get/'</script>")


def send_reply_get(request,id):
    data=Complaint.objects.get(id=id)
    return render(request,'admin/send reply - Copy.html',{'data':data})

def send_reply_post(request):
    reply=request.POST['textarea']
    cid=request.POST['c_id']
    data=Complaint.objects.filter(id=cid).update(reply=reply,status="replied")
    return HttpResponse("<script>alert('reply send successfully');window.location='/myapp/view_complaint_get/'</script>")

def staff_view_get(request):

    vs=Staff.objects.all().order_by('-id')
    return render(request,'admin/staff view.html',{'data':vs})

def delete_staff(request,id):
    Staff.objects.get(id=id).delete()
    return HttpResponse("<script>alert('deleted successfully');window.location='/myapp/staff_view_get/'</script>")


def staff_view_post(request):
    search=request.POST["search"]
    vs = Staff.objects.filter(staff_name__icontains=search)
    return render(request, 'admin/staff view.html', {'data': vs})


def user_view_get(request):
    data=User.objects.all()
    return render(request,'admin/User View - Copy.html',{'data':data})

def user_view_post(request):
    search= request.POST["textfield"]

    data = User.objects.filter(user_name__icontains=search)
    return render(request, 'admin/User View - Copy.html', {'data': data})

def change_psw_get(request):
    return render(request, 'admin/password - Copy.html')

def change_psw_post(request):
    current_psw = request.POST['textfield']
    new_psw = request.POST['textfield2']
    confirm_psw = request.POST['textfield3']
    ch=Login.objects.filter(id=request.session['lid'],password=current_psw)
    if ch.exists():
        ch1=Login.objects.get(id=request.session['lid'],password=current_psw)
        if new_psw==confirm_psw:
            Login.objects.filter(id=request.session['lid']).update(password=confirm_psw)
            return HttpResponse("<script>alert('password changed successfully');window.location='/myapp/login_get/'</script>")
        else:
            return HttpResponse("<script>alert('incorrect password');window.location='/myapp/change_psw_get/'</script>")
    else:
        return HttpResponse("<script>alert('please enter your current password');window.location='/myapp/change_psw_get/'</script>")

def view_complaint_get(request):
    data=Complaint.objects.all()
    return render(request,'admin/view complaint - Copy.html',{'data':data})

def view_complaint_post(request):
    from_date = request.POST['textfield']
    to = request.POST['textfield2']
    data = Complaint.objects.filter(date__range=[from_date, to])
    return render(request, 'admin/view complaint - Copy.html', {'data': data})

def view_news_get(request):
    data = News.objects.all().order_by('-id')
    return render(request, 'admin/view news - Copy.html', {'data': data})


def view_news_post(request):
    fromdate=request.POST['textfield']
    to=request.POST['textfield2']
    data=News.objects.filter(date__range=[fromdate,to])
    return render(request,'admin/view news - Copy.html',{'data':data})

#staff

#
# def add_article_get(request):
#     return render(request,'staff/add_article.html')
#
# def add_article_post(request):
#     news_description = request.POST['textfield4']
#     vg=Article()
#     vg.news_description=news_description
#     vg.NEWS_id=News.objects.get(STAFF__LOGIN_id=request.session['lid']).id
#     vg.save()
#     return HttpResponse("ok")

def add_news_get(request):
    return render(request,'staff/add_news.html')

def add_news_post(request):
    # date = request.POST['textfield']
    news = request.POST['textfield3']
    photo = request.FILES['fileField']
    latilute = request.POST['textfield1']
    longitude= request.POST['textfield2']
    place= request.POST['place']
    district= request.POST['district']



    ################################################


    # import pandas as pd
    # import numpy as np
    # import tensorflow as tf
    # from sklearn.model_selection import train_test_split
    # from sklearn.preprocessing import LabelEncoder
    # from tensorflow.keras.preprocessing.text import Tokenizer
    # from tensorflow.keras.preprocessing.sequence import pad_sequences
    # from tensorflow.keras.models import Sequential
    # from tensorflow.keras.layers import Embedding, Conv1D, GlobalMaxPooling1D, Dense, Dropout
    #
    # # Load the data
    # data = pd.read_csv(r"C:\Users\Risha\PycharmProjects\fake_news\data.csv")  # Replace with your actual file path
    #
    # # Combine headline and body (optional)
    # data["text"] = data["Headline"] + " " + data["Body"]
    #
    # data["text"] = data["text"].fillna("").astype(str).str.lower()
    #
    # # Encode labels
    # label_encoder = LabelEncoder()
    # data["Label"] = label_encoder.fit_transform(data["Label"])  # 'fake' -> 0, 'real' -> 1
    #
    # # Train-test split
    # X_train, X_test, y_train, y_test = train_test_split(
    #     data["text"], data["Label"], test_size=0.2, random_state=42
    # )
    #
    # # Tokenize and pad sequences
    # max_words = 20000  # Vocabulary size
    # max_len = 200  # Maximum sequence length
    #
    # print(X_train, X_test)
    #
    # tokenizer = Tokenizer(num_words=max_words)
    # tokenizer.fit_on_texts(X_train)
    #
    # X_train_seq = tokenizer.texts_to_sequences(X_train)
    # X_test_seq = tokenizer.texts_to_sequences(X_test)
    #
    # X_train_padded = pad_sequences(X_train_seq, maxlen=max_len, padding="post")
    # X_test_padded = pad_sequences(X_test_seq, maxlen=max_len, padding="post")
    #
    # # CNN Model
    # embedding_dim = 100
    #
    # model = Sequential([
    #     Embedding(max_words, embedding_dim, input_length=max_len),
    #     Conv1D(128, 5, activation="relu"),  # 128 filters, kernel size 5
    #     GlobalMaxPooling1D(),
    #     Dense(64, activation="relu"),
    #     Dropout(0.5),
    #     Dense(1, activation="sigmoid")  # Binary classification
    # ])
    #
    # model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
    #
    # # Train the model
    # batch_size = 32
    # epochs = 5
    #
    # history = model.fit(
    #     X_train_padded, y_train,
    #     validation_data=(X_test_padded, y_test),
    #     batch_size=batch_size,
    #     epochs=epochs
    # )
    #
    # # Evaluate the model
    # loss, accuracy = model.evaluate(X_test_padded, y_test)
    # print(f"Test Accuracy: {accuracy * 100:.2f}%")
    #
    # model.save("fake_news_cnn_model.h5")
    # print("Model saved as fake_news_cnn_model.h5")
    #
    # new_text = [news]
    #
    # # Convert the text to sequences
    # new_text_seq = tokenizer.texts_to_sequences(new_text)
    #
    # # Pad the sequences
    # new_text_padded = pad_sequences(new_text_seq, maxlen=max_len, padding="post")
    #
    # # Predict
    # predictions = model.predict(new_text_padded)
    #
    # # Convert predictions to labels
    # predicted_labels = ["real" if pred > 0.5 else "fake" for pred in predictions]
    #
    # print(predicted_labels, "hiii")

    ##################################################



    # date=datetime.now().strftime("%Y%m%d-%H%M%S")+".jpg"
    # fs=FileSystemStorage()
    # fs.save(date,photo)
    # path=fs.url(date)

    data=News()
    data.latitude=latilute
    data.longitude=longitude
    data.date=datetime.now()
    data.news_title=news
    data.photo=photo
    data.place=place
    data.district=district
    data.STAFF_id=Staff.objects.get(LOGIN_id=request.session['lid']).id
    data.save()
    return HttpResponse("<script>alert('added successfully');window.location='/myapp/add_news_get/'</script>")
def change_psw_staff_get(request):
    return render(request, 'staff/password - Copy.html')

def change_psw_staff_post(request):
    current_psw = request.POST['textfield']
    new_psw = request.POST['textfield2']
    confirm_psw = request.POST['textfield3']
    ch = Login.objects.filter(id=request.session['lid'], password=current_psw)
    if ch.exists():
        ch1 = Login.objects.get(id=request.session['lid'], password=current_psw)
        if new_psw == confirm_psw:
            Login.objects.filter(id=request.session['lid']).update(password=confirm_psw)
            return HttpResponse(
                "<script>alert('password changed successfully');window.location='/myapp/login_get/'</script>")
        else:
            return HttpResponse(
                "<script>alert('incorrect password');window.location='/myapp/change_psw_staff_get/'</script>")
    else:
        return HttpResponse(
            "<script>alert('please enter your current password');window.location='/myapp/change_psw_staff_get/'</script>")



def Staffview_news_get(request):
    data = News.objects.all().order_by('-id')
    return render(request, 'staff/view news.html', {'data': data})

def Staffview_news_post(request):
    fromdate = request.POST['textfield']
    to = request.POST['textfield2']
    data = News.objects.filter(date__range=[fromdate, to])
    return render(request, 'admin/view news - Copy.html', {'data': data})

    # from datetime import datetime
    # dt=datetime.now().strftime('%Y%m%d-%H%M%S')+".jpg"
    # fs=FileSystemStorage()
    # fs.save(dt,photo)
    # path=fs.url(dt)
    #
    # obj=News()
    # obj.date=date
    # obj.STAFF=Staff.objects.get(LOGIN__id=request.session['lid'])
    # obj.news_title=news
    # obj.photo=path
    # obj.save()
    # return HttpResponse("<script>alert('Added Succesfully');window.location='/myapp/staffhome_get/'</script>")

def edit_staffview_news_get(request,id):
    vd=News.objects.get(id=id)
    return render(request,"staff/edit_news.html",{"data":vd})

def edit_staffview_news_post(request):
    id = request.POST['id']
    # place=request.POST['textfield2']
    news=request.POST['textfield3']
    place = request.POST['place']
    district = request.POST['district']


    vd = News.objects.get(id=id)
    from datetime import datetime

    if 'fileField' in request.FILES:
        photo = request.FILES['fileField']

        # dt = datetime.now().strftime('%Y%m%d-%H%M%S') + ".jpg"
        # fs = FileSystemStorage()
        # fs.save(dt, photo)
        # path = fs.url(dt)
        vd.photo = photo
        vd.save()

    vd.place = place
    vd.news_title= news
    vd.date=datetime.now().today()
    vd.place=place
    vd.district=district
    vd.STAFF_id=Staff.objects.get(LOGIN_id=request.session['lid'])
    vd.save()
    return HttpResponse("<script>alert('edited Succesfully');window.location='/myapp/Staffview_news_get/'</script>")

def view_profile(request):
    staff = Staff.objects.get(LOGIN=request.session['lid'])
    return render(request, 'staff/view profile.html', {'data': staff})

def delete_staffview_news_get(request, id):
    News.objects.get(id=id).delete()
    return HttpResponse("<script>alert('deleted successfully');window.location='/myapp/Staffview_news_get/'</script>")



def delete_staffview_article_get(request, id):
    Article.objects.get(id=id).delete()
    return HttpResponse("<script>alert('deleted successfully');window.location='/myapp/Staffview_news_get/'</script>")


def article_views_staff_get(request,id):
    data = Article.objects.filter(NEWS_id=id)
    return render(request, 'staff/view article.html', {'data': data})

def article_view_staff_post(request):
    search=request.POST['search']
    # data=Article.objects.filter(=(,))
    return render(request,'staff/view article.html')




def send_notification_get(request):
    return render(request,'staff/send_notification.html')

def send_notification_post(request):
    # date = request.POST['textfield']
    notification = request.POST['textfield2']

    vg = Notification()
    vg.notification = notification
    vg.date = datetime.now().today()
    vg.STAFF_id=Staff.objects.get(LOGIN_id=request.session['lid']).id
    vg.save()

    return HttpResponse("<script>alert('send successfully');window.location='/myapp/send_notification_get/'</script>")

def register_get(request):
    return render(request,'user/register.html')

def register_post(request):
    name = request.POST['textfield']
    phone_number = request.POST['textfield2']
    email = request.POST['textfield3']
    pin = request.POST['textfield4']
    post = request.POST['textfield5']
    place = request.POST['textfield6']
    district = request.POST['textfield7']
    gender = request.POST['textfield8']
    return HttpResponse("ok")

def staff_view_assign_work(request):
    data=Assign_Work.objects.filter(STAFF__LOGIN_id=request.session['lid']).order_by('-id')
    return render(request,'staff/view assign work.html',{'data':data})

def view_report_get(request):
    data=News.objects.exclude(STAFF__LOGIN_id=request.session['lid']).order_by('-id')
    return render(request,'staff/view report.html',{'data':data})


def update_work(request,id):
    request.session['wid']=id
    return render(request,'staff/update status.html')

def update_work_post(request):
    status=request.POST['status']
    obj=Assign_Work.objects.get(id=request.session['wid'])
    obj.status=status
    obj.save()
    return redirect('/myapp/staff_view_assign_work/#meetings')




def view_report_post(request):
    from_date = request.POST.get('textfield')
    to_date = request.POST.get('textfield2')

    if from_date and to_date:
        data = News.objects.filter(
            date__range=[from_date, to_date]
        ).exclude(
            STAFF__LOGIN_id=request.session['lid']
        ).order_by('-id')
    else:
        data = News.objects.exclude(STAFF__LOGIN_id=request.session['lid']).order_by('-id')
    return render(request, 'staff/view report.html', {'data': data})


# def view_report_post(request):
#     from_date = request.POST['textfield']
#     to = request.POST['textfield2']
#     data = News.objects.filter(date__range=[from_date, to]).exclude(STAFF__LOGIN_id=request.session['lid']).order_by('-id')
#     return render(request,'staff/view report.html',{'data':data})

#def report_get(request):
 #   return render(request,'user/report.html')

#def report_post(request):
 #   reason = request.POST['textfield']

  #  return HttpResponse("ok")


def send_complaint_get(request):
    return render(request,'user/send_complaint.html')

def send_complaint_post(request):
    complaint = request.POST['complaint']
    lid = request.POST['lid']
    cobj=Complaint()
    cobj.complaint = complaint
    cobj.reply="pending"
    cobj.status="pending"
    cobj.date=datetime.now()
    cobj.USER=User.objects.get(LOGIN_id=lid)
    cobj.save()
    return JsonResponse({"status":"ok"})

# def user_upload_post(request):
#     news = request.POST['title']
#     photo = request.FILES['photo']
#     lid = request.POST['lid']
#     cobj=Post_News()
#     cobj.news_title = news
#     cobj.photo=photo
#     cobj.status="pending"
#     cobj.date=datetime.now()
#     cobj.USER=User.objects.get(LOGIN_id=lid)
#     cobj.save()
#     return JsonResponse({"status":"ok"})

#
# import pickle
# import numpy as np
# from datetime import datetime
# from django.http import JsonResponse
# from tensorflow.keras.models import load_model
# from tensorflow.keras.preprocessing.sequence import pad_sequences
# from .models import Post_News, User
#
# # Load once
# model = load_model("E:\\Regional\\FAKE NEWS\\fake_news\\myapp\\fake_news_cnn_models.h5")
#
# with open("E:\\Regional\\FAKE NEWS\\fake_news\\myapp\\tokenizer.pkl", "rb") as f:
#     tokenizer = pickle.load(f)
#
# max_len = 200
#
# def check_fake_news(text):
#     seq = tokenizer.texts_to_sequences([text])
#     padded = pad_sequences(seq, maxlen=max_len, padding="post")
#
#     prediction = model.predict(padded)[0][0]
#
#     return "real" if prediction > 0.5 else "fake"
#
#
# def user_upload_post(request):
#     news = request.POST['title']
#     photo = request.FILES['photo']
#     lid = request.POST['lid']
#
#     result = check_fake_news(news)
#
#     if result == "fake":
#         return JsonResponse({
#             "status": "failed",
#             "message": "Fake news detected. Not saved.",
#             "prediction": result
#         })
#
#     cobj = Post_News()
#     cobj.news_title = news
#     cobj.photo = photo
#     cobj.status = result
#     cobj.date = datetime.now()
#     cobj.USER = User.objects.get(LOGIN_id=lid)
#     cobj.save()
#
#     return JsonResponse({
#         "status": "ok",
#         "prediction": result
#     })





import re
import pickle
import numpy as np
import requests
from bs4 import BeautifulSoup
from datetime import datetime
from django.http import JsonResponse
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from rapidfuzz import fuzz
from .models import Post_News, User


# ✅ Load ML model
model = load_model("E:\\Regional\\FAKE NEWS\\fake_news\\myapp\\fake_news_cnn_models.h5")

with open("E:\\Regional\\FAKE NEWS\\fake_news\\myapp\\tokenizer.pkl", "rb") as f:
    tokenizer = pickle.load(f)

MAX_LEN = 200


# ✅ Clean text ONLY for processing (safe)
def clean_text(text):
    text = text.lower()
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


# ✅ Detect corrupted Malayalam
def is_corrupted_text(text):
    words = text.split()
    if len(words) == 0:
        return True

    bad_words = 0
    for w in words:
        if len(set(w)) < len(w) / 2:
            bad_words += 1

    return bad_words > len(words) * 0.4


# ✅ ML prediction
def check_fake_news_ml(text):
    seq = tokenizer.texts_to_sequences([text])
    padded = pad_sequences(seq, maxlen=MAX_LEN, padding="post")

    pred = model.predict(padded)[0][0]

    if pred >= 0.6:
        return "real", float(pred)
    else:
        return "fake", float(1 - pred)


# ✅ Scrape news
def scrape_news():
    urls = [
        "https://www.manoramaonline.com/news/latest-news.html",
        "https://www.mathrubhumi.com/news/latest-news",
        "https://www.asianetnews.com/latest-news",
        "https://www.reporterlive.com/news"
    ]

    headlines = []

    for url in urls:
        try:
            res = requests.get(url, timeout=5)
            soup = BeautifulSoup(res.text, 'html.parser')

            for tag in soup.find_all(['h1', 'h2', 'h3']):
                text = tag.get_text()
                text = clean_text(text)

                if text and len(text.split()) >= 5:
                    headlines.append(text)

        except Exception as e:
            print("Scraping error:", e)

    return list(set(headlines))


# ✅ Similarity check
def similarity_check(user_news):
    news_list = scrape_news()

    if not news_list:
        return 0

    corpus = news_list + [user_news]

    vectorizer = TfidfVectorizer(
        analyzer='word',
        token_pattern=r'[\u0D00-\u0D7Fa-zA-Z]+',
        ngram_range=(1, 2)
    )

    tfidf_matrix = vectorizer.fit_transform(corpus)

    sim_scores = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1])[0]
    tfidf_max = sim_scores.max()

    fuzzy_scores = [
        fuzz.token_set_ratio(user_news, news) / 100
        for news in news_list
    ]

    fuzzy_max = max(fuzzy_scores)

    final_score = (0.6 * tfidf_max) + (0.4 * fuzzy_max)

    print("TF-IDF:", tfidf_max)
    print("Fuzzy:", fuzzy_max)
    print("Similarity:", final_score)

    return final_score


# ✅ MAIN API
def user_upload_post(request):
    try:
        original_news = request.POST['title']   # ✅ KEEP ORIGINAL
        photo = request.FILES['photo']
        lid = request.POST['lid']
    except:
        return JsonResponse({"status": "error", "message": "Invalid input"})

    print("ORIGINAL INPUT:", original_news)

    # ✅ Clean ONLY for processing
    processed_news = clean_text(original_news)
    print("PROCESSED:", processed_news)

    # 🔥 STEP 0: Corrupted text → allow (avoid blocking real)
    if is_corrupted_text(processed_news):
        cobj = Post_News()
        cobj.news_title = original_news   # ✅ SAVE ORIGINAL
        cobj.photo = photo
        cobj.status = "real"
        cobj.date = datetime.now()
        cobj.USER = User.objects.get(LOGIN_id=lid)
        cobj.save()

        return JsonResponse({
            "status": "ok",
            "message": "Uploaded (text unclear but allowed)"
        })

    # 🔥 STEP 1: ML prediction
    ml_result, ml_conf = check_fake_news_ml(processed_news)
    print("ML:", ml_result, ml_conf)

    # 🔥 STEP 2: Similarity
    sim_score = similarity_check(processed_news)

    # 🔥 FINAL DECISION

    # ✅ Strong REAL
    if ml_result == "real" and ml_conf >= 0.7:
        allow = True
        reason = "High confidence ML"

    # ✅ Similarity support
    elif sim_score >= 0.35:
        allow = True
        reason = "Similarity match"

    # ❌ Strong FAKE
    elif ml_result == "fake" and ml_conf >= 0.8:
        allow = False
        reason = "Strong fake detected"

    # ⚠️ Allow (important fix)
    else:
        allow = True
        reason = "Allowed (uncertain)"

    # 🔴 BLOCK
    if not allow:
        return JsonResponse({
            "status": "failed",
            "message": reason,
            "ml_confidence": ml_conf,
            "similarity": sim_score
        })

    # ✅ SAVE ORIGINAL TEXT
    cobj = Post_News()
    cobj.news_title = original_news   # ✅ IMPORTANT FIX
    cobj.photo = photo
    cobj.status = "real"
    cobj.date = datetime.now()
    cobj.USER = User.objects.get(LOGIN_id=lid)
    cobj.save()

    return JsonResponse({
        "status": "ok",
        "message": "News uploaded",
        "reason": reason,
        "ml_confidence": ml_conf,
        "similarity": sim_score
    })







def delete_post(request):
    id=request.POST['id']
    Post_News.objects.get(id=id).delete()
    return JsonResponse({'status':'ok'})

def delete_feedback(request):
    id=request.POST['id']
    Feedback.objects.get(id=id).delete()
    return JsonResponse({'status':'ok'})


def send_feeback_post(request):
    feedback = request.POST['feedback']
    rating = request.POST['rating']
    lid = request.POST['lid']
    cobj=Feedback()
    cobj.feedback = feedback
    cobj.rating=rating

    cobj.date=datetime.now()
    cobj.USER=User.objects.get(LOGIN_id=lid)
    cobj.save()
    return JsonResponse({"status":"ok"})

def send_news_get(request):
    return render(request,'user/detection.html')

# def send_news_post(request):
#     news = request.POST['detection']
#
#     import pandas as pd
#     import numpy as np
#     import tensorflow as tf
#     from sklearn.model_selection import train_test_split
#     from sklearn.preprocessing import LabelEncoder
#     from tensorflow.keras.preprocessing.text import Tokenizer
#     from tensorflow.keras.preprocessing.sequence import pad_sequences
#     from tensorflow.keras.models import Sequential
#     from tensorflow.keras.layers import Embedding, Conv1D, GlobalMaxPooling1D, Dense, Dropout
#
#     # Load the data
#     data = pd.read_csv(r"E:\Regional\FAKE NEWS\fake_news\data.csv")  # Replace with your actual file path
#
#     # Combine headline and body (optional)
#     data["text"] = data["Headline"] + " " + data["Body"]
#
#     data["text"] = data["text"].fillna("").astype(str).str.lower()
#
#     # Encode labels
#     label_encoder = LabelEncoder()
#     data["Label"] = label_encoder.fit_transform(data["Label"])  # 'fake' -> 0, 'real' -> 1
#
#     # Train-test split
#     X_train, X_test, y_train, y_test = train_test_split(
#         data["text"], data["Label"], test_size=0.2, random_state=42
#     )
#
#     # Tokenize and pad sequences
#     max_words = 20000  # Vocabulary size
#     max_len = 200  # Maximum sequence length
#
#     print(X_train, X_test)
#
#     tokenizer = Tokenizer(num_words=max_words)
#     tokenizer.fit_on_texts(X_train)
#
#     X_train_seq = tokenizer.texts_to_sequences(X_train)
#     X_test_seq = tokenizer.texts_to_sequences(X_test)
#
#     X_train_padded = pad_sequences(X_train_seq, maxlen=max_len, padding="post")
#     X_test_padded = pad_sequences(X_test_seq, maxlen=max_len, padding="post")
#
#     # CNN Model
#     embedding_dim = 100
#
#     model = Sequential([
#         Embedding(max_words, embedding_dim, input_length=max_len),
#         Conv1D(128, 5, activation="relu"),  # 128 filters, kernel size 5
#         GlobalMaxPooling1D(),
#         Dense(64, activation="relu"),
#         Dropout(0.5),
#         Dense(1, activation="sigmoid")  # Binary classification
#     ])
#
#     model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
#
#     # Train the model
#     batch_size = 32
#     epochs = 5
#
#     history = model.fit(
#         X_train_padded, y_train,
#         validation_data=(X_test_padded, y_test),
#         batch_size=batch_size,
#         epochs=epochs
#     )
#
#     # Evaluate the model
#     loss, accuracy = model.evaluate(X_test_padded, y_test)
#     print(f"Test Accuracy: {accuracy * 100:.2f}%")
#
#     model.save("fake_news_cnn_model.h5")
#     print("Model saved as fake_news_cnn_model.h5")
#
#     new_text = [news]
#
#     # Convert the text to sequences
#     new_text_seq = tokenizer.texts_to_sequences(new_text)
#
#     # Pad the sequences
#     new_text_padded = pad_sequences(new_text_seq, maxlen=max_len, padding="post")
#
#     # Predict
#     predictions = model.predict(new_text_padded)
#
#     # Convert predictions to labels
#     predicted_labels = ["real" if pred > 0.5 else "fake" for pred in predictions]
#
#     print(predicted_labels, "hiii")
#
#     ##################################################
#
#
#
#     return JsonResponse({"status":"ok",'result':predicted_labels[0]})


import pickle
from django.http import JsonResponse
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences

# Load once when server starts
model = load_model("fake_news_cnn_model.h5")

with open(r"E:\Regional\FAKE NEWS\fake_news\myapp\tokenizer.pkl2", "rb") as f:
    tokenizer = pickle.load(f)

with open(r"E:\Regional\FAKE NEWS\fake_news\myapp\label_encoder.pkl2", "rb") as f:
    label_encoder = pickle.load(f)


# def send_news_post(request):
#     if request.method == "POST":
#         news = request.POST.get("detection", "").strip().lower()
#
#         if not news:
#             return JsonResponse({
#                 "status": "error",
#                 "message": "No news text provided"
#             })
#
#         max_len = 200
#
#         seq = tokenizer.texts_to_sequences([news])
#         padded = pad_sequences(seq, maxlen=max_len, padding="post")
#
#         prediction = model.predict(padded)[0][0]
#
#         predicted_class = 1 if prediction > 0.5 else 0
#
#         result = label_encoder.inverse_transform([predicted_class])[0]
#
#         return JsonResponse({
#             "status": "ok",
#             "result": result,
#             "confidence": round(float(prediction), 4)
#         })
#
#     return JsonResponse({
#         "status": "error",
#         "message": "Invalid request"
#     })

def view_notification_get(request):
    return render(request,'user/view_notification.html')

def view_notification_post(request):
    return HttpResponse("ok")


def view_reply_get(request):
    return render(request,'user/view_reply.html')

def view_reply_post(request):
  return HttpResponse("ok")

def add_articlestaff_get(request,id):
    data=News.objects.get(id=id)
    return render(request,'staff/add_article.html',{"data":data})



def add_articlestaff_post(request):
    news_description = request.POST['textfield4']
    nid=request.POST['nid']


    vg = Article()
    vg.news_description = news_description
    vg.NEWS_id = nid
    vg.save()
    return HttpResponse("<script>alert('added successfully');window.location='/myapp/Staffview_news_get/'</script>")


def edit_articlestaff_get(request,id):
    data=Article.objects.get(id=id)
    return render(request,'staff/edit_article.html',{"data":data})



def edit_articlestaff_post(request):
    news_description = request.POST['textfield4']
    nid=request.POST['nid']


    vg = Article.objects.get(id=nid)
    vg.news_description = news_description

    vg.save()
    return HttpResponse("<script>alert('Updated  successfully');window.location='/myapp/Staffview_news_get/'</script>")


def view_articlestaff_post(request):
    lg=Article.objects.get(lo)






# ===========================================user========================================


def register_user_get(request):
    return render(request,'user/register.html')

def register_user_post(request):
    name=request.POST['name']
    phone_number=request.POST['phone']
    email=request.POST['email']
    pin=request.POST['pin']
    post=request.POST['post']
    place=request.POST['place']
    district=request.POST['district']
    gender=request.POST['gender']
    photo=request.FILES['photo']
    password=request.POST['password']

    lg=Login()
    lg.username=email
    lg.password=password
    lg.type="user"
    lg.save()

    vg = User()
    vg.user_name = name
    vg.phone_number = phone_number
    vg.email = email
    vg.place = place
    vg.pin = pin
    vg.post = post
    vg.district = district
    vg.gender = gender
    vg.photo=photo
    vg.LOGIN=lg
    vg.save()
    return JsonResponse({"status":"ok"})



def view_profile_user_get(request):
    lid=request.POST['lid']
    data=User.objects.get(LOGIN_id=lid)
    return JsonResponse({"status":"ok",
                         "name":data.user_name,
                         "phone_number":data.phone_number,
                         "email":data.email,
                         "photo":request.build_absolute_uri(data.photo.url)if data.photo else "",
                         "place":data.place,
                         "pin":data.pin,
                         "post":data.post,
                         "district":data.district,
                         "gender":data.gender,
                         })


def edit_profile_user_get(request):
    lid=request.POST['lid']
    name = request.POST['name']
    phone_number = request.POST['phone']
    email = request.POST['email']
    pin = request.POST['pin']
    post = request.POST['post']
    place = request.POST['place']
    district = request.POST['district']
    gender = request.POST['gender']

    us=User.objects.get(LOGIN_id=lid)
    if 'photo' in request.FILES:
        photo = request.FILES['photo']
        us.photo=photo
        us.save()

    us.user_name = name
    us.phone_number = phone_number
    us.email = email
    us.place = place
    us.pin = pin
    us.post = post
    us.district = district
    us.gender = gender
    us.save()
    return JsonResponse({"status":"ok"})





def user_login_post(request):
    user_name = request.POST['name']
    password = request.POST['password']
    lg1=Login.objects.filter(username=user_name,password=password)
    if lg1.exists():
        lg2=Login.objects.get(username=user_name,password=password)
        lid=lg2.id
        if lg2.type=="user":
            return JsonResponse({"status":"ok",'lid':str(lid)})
        else:
            return JsonResponse({"status":"no"})
    else:
        return JsonResponse({"status": "no"})


def user_change_psw_post(request):
    current_psw = request.POST['current']
    new_psw = request.POST['newpass']
    confirm_psw = request.POST['confirm']
    lid = request.POST['lid']
    ch = Login.objects.filter(id=lid, password=current_psw)
    if ch.exists():
        ch1 = Login.objects.get(id=lid, password=current_psw)
        if new_psw == confirm_psw:
            Login.objects.filter(id=lid).update(password=confirm_psw)
            return JsonResponse({"status": "ok"})
        else:
            return JsonResponse({"status": "no"})
    else:
        return JsonResponse({"status": "no"})


def user_view_news_get(request):
    data = News.objects.all()
    l = []
    for i in data:
        l.append({
                  "id": i.id,
                  "news_title": i.news_title,
                  # "place": i.place,
                  "latitude":i.latitude,
                  "longitude": i.longitude,
                  "photo": request.build_absolute_uri(i.photo.url)if i.photo else "",
                  "date": i.date,
                  "staff": i.STAFF.staff_name,
                  })
    print(l,'lllllllllll')
    return JsonResponse({"status": "ok", "data": l})


def user_view_post_get(request):
    lid=request.POST['lid']
    data = Post_News.objects.filter(USER__LOGIN_id=lid)
    l = []
    for i in data:
        l.append({
                  "id": i.id,
                  "news_title": i.news_title,
                  "photo": request.build_absolute_uri(i.photo.url)if i.photo else "",
                  "date": i.date,
                  })
    print(l,'lllllllllll')
    return JsonResponse({"status": "ok", "data": l})
def user_view_others_post_get(request):
    lid=request.POST['lid']
    data = Post_News.objects.exclude(USER__LOGIN_id=lid)
    l = []
    for i in data:
        l.append({
                  "id": i.id,
                  "news_title": i.news_title,
                  "photo": request.build_absolute_uri(i.photo.url)if i.photo else "",
                  "date": i.date,
                  })
    print(l,'lllllllllll')
    return JsonResponse({"status": "ok", "data": l})


def user_view_notification_get(request):
    data = Notification.objects.all().order_by('-id')
    l = []
    for i in data:
        l.append({
            "id": i.id,
            "notification": i.notification,
            "date": i.date,
            "staff": i.STAFF.staff_name,
                  })
    return JsonResponse({"status": "ok", "data": l})



def article_views_user_get(request):
    data = Article.objects.all()
    l=[]
    for i in data:
        l.append({
                  "id": i.id,
                  "news_description":i.news_description,
                  "news_title":i.NEWS.news_title,
                  # "place":i.NEWS.place,
                  "photo":i.NEWS.photo,
                  "date":i.NEWS.date,
                  "staff":i.NEWS.STAFF.staff_name,
                  })
    return JsonResponse({"status":"ok","data":l})



def report_views_user_get(request):
    data = Article.objects.all()
    l=[]
    for i in data:
        l.append({"reason":i.reason,
                  "user":i.NEWS.USER.user_name,
                  "article":i.NEWS.ARTICLE.news_description,
                  })
    return JsonResponse({"status":"ok","data":l})

def add_report_user_get(request):
    lid = request.POST['lid']
    article = request.POST['article_id']
    reason = request.POST['reason']
    robj=Report()
    robj.USER=User.objects.get(LOGIN_id=lid)
    robj.ARTICLE_id=article
    robj.reason=reason
    from datetime import datetime
    robj.date=datetime.now().date()
    robj.save()
    return JsonResponse({"status":"ok"})


def view_reply_user_get(request):
    lid=request.POST['lid']
    data=Complaint.objects.filter(USER__LOGIN_id=lid)
    l=[]
    for i in data:
        l.append({"date":i.date,
                  "complaint": i.complaint,
                  "status": i.status,
                  "reply": i.reply,
                  "id": i.id,
                  })
    return JsonResponse({"status": "ok", "data": l})

def Viewfeedback(request):
    lid=request.POST['lid']
    data=Feedback.objects.filter(USER__LOGIN_id=lid)
    l=[]
    for i in data:
        l.append({"date":i.date,
                  "feedback": i.feedback,
                  "rating": i.rating,
                  "id": i.id,
                  })
    return JsonResponse({"status": "ok", "data": l})


def home_get(request):
    return render(request,"admin/index.html")

def staff_get(request):
    return render(request,"staff/staffindex.html")


def forgot_password(request):
    email = request.POST['email']
    res = Login.objects.filter(username=email)


    if res.exists():
        import random
        new_pass = random.randint(0000, 9999)
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login("fnews2029@gmail.com", "ldpn qcka rvff kbwi")  # App Password
        to = email
        subject = "Test Email"
        body = "Your new password is " + str(new_pass)
        msg = f"Subject: {subject}\n\n{body}"
        server.sendmail("s@gmail.com", to, msg)
        # Disconnect from the server
        server.quit()
        ress = Login.objects.filter(username=email).update(password=new_pass)
        return JsonResponse({"status": "ok"})
    else:
        return JsonResponse({"status": "no"})




import pickle
import re
from django.http import JsonResponse
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences

# Load model
model = load_model(r"E:\Regional\FAKE NEWS\fake_news\myapp\fake_news_cnn_models.h5")

with open(r"E:\Regional\FAKE NEWS\fake_news\myapp\tokenizer.pkl", "rb") as f:
    tokenizer = pickle.load(f)

with open(r"E:\Regional\FAKE NEWS\fake_news\myapp\label_encoder.pkl2", "rb") as f:
    label_encoder = pickle.load(f)


def clean_text(text):
    return re.sub(r"[^\u0D00-\u0D7F\s]", "", text)


def send_news_post(request):
    if request.method == "POST":
        news = request.POST.get("detection", "").strip()

        if not news:
            return JsonResponse({
                "status": "error",
                "message": "No news text provided"
            })

        import re
        news = re.sub(r"[^\u0D00-\u0D7F\s]", "", news)

        max_len = 200
        seq = tokenizer.texts_to_sequences([news])
        padded = pad_sequences(seq, maxlen=max_len, padding="post")

        prediction = model.predict(padded)[0][0]
        prediction = float(prediction)

        predicted_class = 1 if prediction > 0.5 else 0

        # 🔥 Manual label
        if predicted_class == 1:
            result = "REAL"
        else:
            result = "FAKE"

        return JsonResponse({
            "status": "ok",
            "result": result,
            "confidence": round(prediction, 4)
        })

    return JsonResponse({
        "status": "error",
        "message": "Invalid request"
    })




# web scrapping
import json
import pickle
import re

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences


# ==============================
# ✅ LOAD MODEL & TOKENIZER
# ==============================
model = load_model("E:/Regional/FAKE NEWS/fake_news/myapp/fake_news_cnn_models.h5")

with open("E:/Regional/FAKE NEWS/fake_news/myapp/tokenizer.pkl", "rb") as f:
    tokenizer = pickle.load(f)

MAX_LEN = 200


# ==============================
# ✅ CLEAN TEXT
# ==============================
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


# ==============================
# ✅ DETECT NEWS API
# ==============================
@csrf_exempt
def detect_news(request):
    if request.method == "POST":
        try:
            text = None

            # ✅ Try JSON input
            if request.body:
                try:
                    data = json.loads(request.body)
                    text = data.get('news')
                except:
                    text = None

            # ✅ Fallback form-data
            if not text:
                text = request.POST.get('news')

            print("FINAL INPUT:", text)

            if not text:
                return JsonResponse({
                    "status": "error",
                    "message": "No text received"
                })

            # ✅ Clean text
            text = clean_text(text)

            # ✅ Tokenize
            seq = tokenizer.texts_to_sequences([text])
            padded = pad_sequences(seq, maxlen=MAX_LEN)

            print("Sequence:", seq)

            # ✅ Predict
            pred = model.predict(padded)[0][0]
            print("Raw Prediction:", pred)

            # ==============================
            # ✅ FINAL DECISION LOGIC (NO CONFUSION)
            # ==============================
            if pred >= 0.5:
                result = "Real"
                confidence = pred
            else:
                result = "Fake"
                confidence = 1 - pred

            print("Final Result:", result)
            print("Confidence:", confidence)

            return JsonResponse({
                "status": "ok",
                "result": result,
                "confidence": float(confidence)
            })

        except Exception as e:
            print("ERROR:", e)
            return JsonResponse({
                "status": "error",
                "message": str(e)
            })

    return JsonResponse({
        "status": "error",
        "message": "Invalid request"
    })




from .scraper import scrape_news

def auto_scrape_detect(request):
    news_list = scrape_news()
    results = []

    for news in news_list:
        text = clean_text(news)

        seq = tokenizer.texts_to_sequences([text])
        padded = pad_sequences(seq, maxlen=MAX_LEN)

        pred = model.predict(padded)[0][0]

        results.append({
            "news": news,
            "result": "Fake" if pred < 0.5 else "Real",
            "confidence": float(pred)
        })

    return JsonResponse(results, safe=False)






################

#
# import json
# import re
# import requests
# from bs4 import BeautifulSoup
# from django.http import JsonResponse
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.metrics.pairwise import cosine_similarity
#
#
# # ✅ Clean Malayalam text
# def clean_textt(text):
#     return re.sub(r'[^\u0D00-\u0D7F\s]', '', text)
#
#
# # ✅ Scrape Malayalam news
# def scrape_newss():
#     urls = [
#          "https://www.manoramaonline.com/news/latest-news.html",
#     "https://www.mathrubhumi.com/news/latest-news",
#     "https://www.asianetnews.com/latest-news",
#     "https://www.reporterlive.com/news"
#     ]
#
#     headlines = []
#
#     for url in urls:
#         try:
#             response = requests.get(url, timeout=5)
#             soup = BeautifulSoup(response.text, 'html.parser')
#
#             for item in soup.find_all(['h2', 'h3']):
#                 text = item.get_text()
#
#                 if text:
#                     text = text.strip()
#                     text = clean_textt(text)
#
#                     if text != "":
#                         headlines.append(text)
#
#         except Exception as e:
#             print("Scraping error:", e)
#
#     return headlines
#
#
# # ✅ Main API
# def check_fake_news_detect(request):
#     try:
#         data = json.loads(request.body)
#         user_news = data.get('news')
#     except:
#         return JsonResponse({"status": "error", "message": "Invalid JSON"})
#
#     # ✅ Validate input
#     if not user_news or user_news.strip() == "":
#         return JsonResponse({"status": "error", "message": "No input given"})
#
#     user_news = clean_textt(user_news)
#
#     print("USER NEWS:", user_news)
#
#     # ✅ Scrape
#     scraped_news = scrape_newss()
#
#     # ✅ Clean all data
#     cleaned_news = []
#
#     for news in scraped_news:
#         if news and isinstance(news, str) and news.strip():
#             cleaned_news.append(news)
#
#     # Add user input
#     cleaned_news.append(user_news)
#
#     # ❌ Prevent crash if no data
#     if len(cleaned_news) < 2:
#         return JsonResponse({
#             "status": "error",
#             "message": "Not enough data for comparison"
#         })
#
#     try:
#         # ✅ TF-IDF (Malayalam friendly)
#         vectorizer = TfidfVectorizer(
#             analyzer='char',
#             ngram_range=(2, 5)
#         )
#
#         tfidf_matrix = vectorizer.fit_transform(cleaned_news)
#
#         similarity_scores = cosine_similarity(
#             tfidf_matrix[-1], tfidf_matrix[:-1]
#         )
#
#         max_score = similarity_scores.max()
#
#         print("Similarity Score:", max_score)
#
#         # ✅ Decision
#         if max_score > 0.3:
#             result = "Real"
#         else:
#             result = "Fake"
#
#         return JsonResponse({
#             "status": "ok",
#             "result": result,
#             "confidence": float(max_score)
#         })
#
#     except Exception as e:
#         print("Error:", e)
#         return JsonResponse({
#             "status": "error",
#             "message": "Processing failed"
#         })



# import json
# import re
# import requests
# from bs4 import BeautifulSoup
# from django.http import JsonResponse
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.metrics.pairwise import cosine_similarity
# from rapidfuzz import fuzz
#
#
# # ✅ Clean Malayalam text
# def clean_textt(text):
#     return re.sub(r'[^\u0D00-\u0D7F\s]', '', text)
#
#
# # ✅ Scrape Malayalam news from multiple sources
# def scrape_newss():
#     urls = [
#         "https://www.manoramaonline.com/news/latest-news.html",
#         "https://www.mathrubhumi.com/news/latest-news",
#         "https://www.asianetnews.com/latest-news",
#         "https://www.reporterlive.com/news"
#     ]
#
#     headlines = []
#
#     for url in urls:
#         try:
#             response = requests.get(url, timeout=5)
#             soup = BeautifulSoup(response.text, 'html.parser')
#
#             for item in soup.find_all(['h2', 'h3']):
#                 text = item.get_text()
#
#                 if text:
#                     text = text.strip()
#                     text = clean_textt(text)
#
#                     if text != "":
#                         headlines.append(text)
#
#         except Exception as e:
#             print("Scraping error:", e)
#
#     return headlines
#
#
# # ✅ MAIN API
# def check_fake_news_detect(request):
#     try:
#         data = json.loads(request.body)
#         user_news = data.get('news')
#     except:
#         return JsonResponse({"status": "error", "message": "Invalid JSON"})
#
#     # ✅ Validate input
#     if not user_news or user_news.strip() == "":
#         return JsonResponse({"status": "error", "message": "No input given"})
#
#     user_news = clean_textt(user_news)
#
#     print("USER NEWS:", user_news)
#
#     # ✅ Scrape news
#     scraped_news = scrape_newss()
#
#     # ✅ Clean all data
#     cleaned_news = []
#
#     for news in scraped_news:
#         if news and isinstance(news, str) and news.strip():
#             cleaned_news.append(news)
#
#     cleaned_news.append(user_news)
#
#     # ❌ Avoid crash
#     if len(cleaned_news) < 2:
#         return JsonResponse({
#             "status": "error",
#             "message": "Not enough data"
#         })
#
#     try:
#         # 🔥 TF-IDF (better for Malayalam)
#         vectorizer = TfidfVectorizer(
#             analyzer='char',
#             ngram_range=(2, 6)
#         )
#
#         tfidf_matrix = vectorizer.fit_transform(cleaned_news)
#
#         similarity_scores = cosine_similarity(
#             tfidf_matrix[-1], tfidf_matrix[:-1]
#         )
#
#         tfidf_max = similarity_scores.max()
#         tfidf_index = similarity_scores.argmax()
#
#         best_tfidf_match = cleaned_news[tfidf_index]
#
#         # 🔥 Fuzzy Matching
#         fuzzy_scores = []
#
#         for news in cleaned_news[:-1]:
#             score = fuzz.ratio(user_news, news) / 100
#             fuzzy_scores.append(score)
#
#         fuzzy_max = max(fuzzy_scores)
#         fuzzy_index = fuzzy_scores.index(fuzzy_max)
#
#         best_fuzzy_match = cleaned_news[fuzzy_index]
#
#         # 🔥 FINAL SCORE
#         final_score = max(tfidf_max, fuzzy_max)
#
#         print("TF-IDF Score:", tfidf_max)
#         print("Fuzzy Score:", fuzzy_max)
#         print("Final Score:", final_score)
#         print("Best TF-IDF Match:", best_tfidf_match)
#         print("Best Fuzzy Match:", best_fuzzy_match)
#
#         # ✅ Decision (Adjusted threshold)
#         if final_score > 0.25:
#             result = "Real"
#         else:
#             result = "Fake"
#
#         return JsonResponse({
#             "status": "ok",
#             "result": result,
#             "confidence": float(final_score),
#             "matched_news": best_fuzzy_match
#         })
#
#     except Exception as e:
#         print("Processing Error:", e)
#         return JsonResponse({
#             "status": "error",
#             "message": "Processing failed"
#         })



################################final code scrapping nlp

import json
import re
import requests
from bs4 import BeautifulSoup
from django.http import JsonResponse
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from rapidfuzz import fuzz


# ✅ Clean Malayalam text
def clean_textt(text):
    text = re.sub(r'[^\u0D00-\u0D7F\s]', '', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


# ✅ Validate Malayalam
def is_valid_malayalam(text):
    mal_chars = re.findall(r'[\u0D00-\u0D7F]', text)
    return len(mal_chars) > len(text) * 0.5


# ✅ Scrape Malayalam news
def scrape_newss():
    urls = [
        "https://www.manoramaonline.com/news/latest-news.html",
        "https://www.mathrubhumi.com/news/latest-news",
        "https://www.asianetnews.com/latest-news",
        "https://www.reporterlive.com/news"
    ]

    headlines = []

    for url in urls:
        try:
            res = requests.get(url, timeout=5)
            soup = BeautifulSoup(res.text, 'html.parser')

            for tag in soup.find_all(['h1', 'h2', 'h3']):
                text = tag.get_text()
                text = clean_textt(text)

                if text and len(text.split()) >= 5:
                    headlines.append(text)

        except Exception as e:
            print("Scraping error:", e)

    return list(set(headlines))


# ✅ MAIN API
def check_news_api(request):
    try:
        data = json.loads(request.body)
        user_news = data.get("news")
    except:
        return JsonResponse({"status": "error", "message": "Invalid JSON"})

    if not user_news or user_news.strip() == "":
        return JsonResponse({"status": "error", "message": "No input"})

    print("RAW INPUT:", user_news)

    user_news = clean_textt(user_news)
    print("CLEANED INPUT:", user_news)

    # ❌ Reject invalid Malayalam
    if not is_valid_malayalam(user_news):
        return JsonResponse({
            "status": "error",
            "message": "Invalid Malayalam text"
        })

    # 🔥 STEP 0: FAKE PATTERN DETECTION (IMPORTANT)
    fake_patterns = [
        "പൊട്ടിത്തെറി",
        "ഞെട്ടിക്കുന്ന",
        "വിശ്വസിക്കാനാകില്ല",
        "വൈറൽ",
        "ഷോക്കിംഗ്",
        "അവിശ്വസനീയ",
        "ക്ലിക്ക്"
    ]

    for word in fake_patterns:
        if word in user_news:
            return JsonResponse({
                "status": "ok",
                "result": "Fake",
                "confidence": 0.9,
                "message": "Clickbait / fake pattern detected"
            })

    # 🔥 STEP 1: Scrape
    news_list = scrape_newss()

    if not news_list:
        return JsonResponse({
            "status": "error",
            "message": "Scraping failed"
        })

    # 🔥 STEP 2: TF-IDF
    corpus = news_list + [user_news]

    vectorizer = TfidfVectorizer(
        analyzer='word',
        token_pattern=r'[\u0D00-\u0D7F]+',
        ngram_range=(1, 2)
    )

    tfidf_matrix = vectorizer.fit_transform(corpus)

    sim_scores = cosine_similarity(
        tfidf_matrix[-1], tfidf_matrix[:-1]
    )[0]

    tfidf_max = sim_scores.max()
    tfidf_index = sim_scores.argmax()
    best_tfidf_match = news_list[tfidf_index]

    # 🔥 STEP 3: Fuzzy similarity
    fuzzy_scores = [
        fuzz.token_set_ratio(user_news, news) / 100
        for news in news_list
    ]

    fuzzy_max = max(fuzzy_scores)
    fuzzy_index = fuzzy_scores.index(fuzzy_max)
    best_fuzzy_match = news_list[fuzzy_index]

    print("TF-IDF:", tfidf_max)
    print("Fuzzy:", fuzzy_max)

    # 🔥 STEP 4: FINAL DECISION (STRICT)

    # ✅ Strong real match
    if tfidf_max >= 0.5 and fuzzy_max >= 0.7:
        result = "Real"
        message = "Strong verified match"

    # ❌ Suspicious (high fuzzy but weak TF-IDF → clickbait)
    elif fuzzy_max > 0.7 and tfidf_max < 0.5:
        result = "Fake"
        message = "Suspicious similarity (clickbait)"

    # ✅ Medium real case
    elif fuzzy_max >= 0.45:
        result = "Real"
        message = "Moderate similarity"

    # ❌ Default fake
    else:
        result = "Fake"
        message = "No strong similarity"

    confidence = (tfidf_max + fuzzy_max) / 2

    return JsonResponse({
        "status": "ok",
        "result": result,
        "confidence": round(float(confidence), 3),
        "matched_news": best_fuzzy_match,
        "message": message
    })








########################3



from django.shortcuts import render
from django.http import JsonResponse
from .models import Comments, Post_News
import datetime


def save_comment(request):
    if request.method == "POST":

        lid     = request.POST.get('lid')
        post_id = request.POST.get('post_id')
        comment = request.POST.get('comment', '').strip()

        if not comment:
            return JsonResponse({'status': 'error', 'message': 'Comment cannot be empty'})

        user     = User.objects.get(LOGIN_id=lid)
        post     = Post_News.objects.get(id=post_id)

        Comments.objects.create(
            USER     = user,
            POSTNEWS = post,
            comment  = comment,
            date     = datetime.date.today(),
            status   = 'active',
        )
        return JsonResponse({'status': 'success', 'message': 'Comment saved'})


    return JsonResponse({'status': 'error', 'message': 'Invalid request'})


def view_comments(request):
    if request.method == "POST":

        post_id = request.POST.get('post_id')
        post    = Post_News.objects.get(id=post_id)

        comments = Comments.objects.filter(
            POSTNEWS = post,
            status   = 'active'
        ).order_by('-date')

        data = []
        for c in comments:
            data.append({
                'id'       : c.id,
                'username' : c.USER.user_name,   # adjust field name as per your User model
                'comment'  : c.comment,
                'date'     : str(c.date),
            })

        return JsonResponse({'status': 'success', 'data': data})


    return JsonResponse({'status': 'error', 'message': 'Invalid request'})


def delete_comment(request):
    if request.method == "POST":
        try:
            comment_id = request.POST.get('comment_id')
            comment    = Comments.objects.get(id=comment_id)
            comment.delete()
            return JsonResponse({'status': 'success', 'message': 'Comment deleted'})
        except Comments.DoesNotExist:
            return JsonResponse({'status': 'error', 'message': 'Comment not found'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)})

    return JsonResponse({'status': 'error', 'message': 'Invalid request'})


def get_comment_count(request):
    if request.method == "POST":
        try:
            post_id = request.POST.get('post_id')
            post    = Post_News.objects.get(id=post_id)
            count   = Comments.objects.filter(POSTNEWS=post, status='active').count()
            return JsonResponse({'status': 'success', 'count': count})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)})

    return JsonResponse({'status': 'error', 'message': 'Invalid request'})