from django.shortcuts import render
from app.models import Webpage
from app.models import *
from django.db.models.functions import Length
# Create your views here.
def insert_topic(request):
    qlto = Topic.objects.all()
    d = {'qlto':qlto}
     
    return render(request,'insert_topic.html',d)




def insert_webpage(request):
    #qlwo = Webpage.objects.all()

    #qlwo = Webpage.objects.filter(topic_name = 'foot ball')

    #qlwo = Webpage.objects.exclude(topic_name  = 'cricket')
    
    #qlwo = Webpage.objects.get(topic_name = 'cricket')  

    #qlwo = Webpage.objects.get(topic_name = 'foot ball')

    #qlwo = Webpage.objects.all().order_by('name')

    #qlwo = Webpage.objects.all().order_by('-name')

   # qlwo = Webpage.objects.all()[2:4:]

    #qlwo = Webpage.objects.all()[::-1]
    
    #qlwo = Webpage.objects.all()[1:4:-1]

    # Webpage.objects.filter(name='rohith').update(name='hardhic')

    #qlwo = Webpage.objects.all().order_by(Length('name'))


    Webpage.objects.filter(topic_name = 'cricket').update(name = 'rahul')

    Webpage.objects.filter(name = 'ajith lal').update(url = 'https://ajith.com')

    new_topic = Topic.objects.get_or_create(topic_name='volleyball')

    # Step 2: update child table FIRST
    Webpage.objects.filter(topic_name__topic_name='vollyball').update(topic_name=new_topic)

    # Step 3: delete old parent AFTER updating child
    Topic.objects.filter(topic_name='vollyball').delete()

    # Step 4: fetch data
    qlwo = Topic.objects.all()

    qlwo = Webpage.objects.all()

    d2 = {'qlwo':qlwo}
    return render(request,'insert_webpage.html',d2)


