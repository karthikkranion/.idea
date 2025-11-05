from django.shortcuts import render
from .models import UnderConstruction
from decouple import config

class UnderConstructionMiddleware:
    def __init__(self,get_response):
        self.get_response =get_response
        print("one time initialization")

    # def __call__(self,request):
    #     print('This is before view')
    #     # response=self.get_response(request)
    #     response=render(request,'uc/under.html')
    #     print('This is after view')
    #     return response
    
    def __call__(self, request):
        if request.user.is_staff:
            return self.get_response(request)
        '''here denoting a unique key in url as ?u=123 means it can access and we can change'''
        uc_key =config('MAINTENANCE_BYPASS_KEY')
        if 'u' in request.GET and request.GET['u'] == uc_key:
            request.session['bypass_key'] = True
            request.session.set_expiry(0)
           
        if request.session.get('bypass_key',False):
            return  self.get_response(request)


        try:
            uc = UnderConstruction.objects.first()
            if uc and uc.is_under:
                context={
                    'uc_duration':uc.uc_duration,
                    'uc_note':uc.uc_note,
                }
                return render(request,'uc/under.html',context)
                
        except:
            pass

        return self.get_response(request)
        
        