"""Run inside the Location container with manage.py shell. All changes roll back."""
from django.db import transaction
from domain.discovery import point, nearby
from domain.models import Place,Area
from django.utils.timezone import now
from datetime import timedelta
from django.test import Client
import os
with transaction.atomic():
    c=Client()
    url='/internal/discover/'
    assert c.post(url).status_code==403
    def call(**data):
        return c.post(url,data,HTTP_X_LOCATION_KEY=os.environ['LOCATION_KEY'])
    def save(i,lat,share='yes'):
        return call(profile=i,action='save',lat=lat,lon=73.85,radius=5,share=share)
    assert save(-1,95).status_code==400
    for i,k in enumerate(['shop','nursery','event','event','shop']):
        Place.objects.create(kind=k,name='QA '+str(i),source_id='test-'+str(i),point=point(18.52+i*0.01,73.85),active=i!=4,ends=now()-timedelta(days=1) if i==3 else None)
    save(-2,18.53)
    save(-3,18.54,'no')
    save(-4,19.2)
    res=save(-1,18.5211).json()
    assert res['area']['lat']==18.52
    assert {i for i in res['growers'] if i<0}=={-2}
    assert [i['name'] for i in res['places'] if i['name'].startswith('QA ')]==['QA 0','QA 1','QA 2']
    assert call(profile=-1,action='clear').json()['area'] is None
    assert not Area.objects.filter(pk=-1).exists()
    print('PostGIS OK')
    transaction.set_rollback(True)
