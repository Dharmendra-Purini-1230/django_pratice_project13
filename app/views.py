from django.shortcuts import render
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

    qlwo = Webpage.objects.all().order_by(Length('name'))

    d2 = {'qlwo':qlwo}

    return render(request,'insert_webpage.html',d2)
