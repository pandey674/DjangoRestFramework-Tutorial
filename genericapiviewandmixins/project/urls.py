"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
# from django.contrib import admin
# from django.urls import path
# from api import views, views2, views3

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     # path('studentapi/', views.StudentList.as_view()),
#     # path('studentapi/', views.StudentCreate.as_view()),
#     # path('studentapi/<int:pk>', views.StudentRetrive.as_view()),
#     # path('studentapi/<int:pk>', views.StudentUpdate.as_view()),
#     # path('studentapi/<int:pk>', views.StudentDestroy.as_view()),

#     path('lcstudentapi/', views2.StudentLC.as_view()),
#     path('rudstudentapi/<int:pk>', views2.StudentRUD.as_view()),

#     # for concrete view class
#     path('studentapi/', views3.StudentListCreate.as_view()),
#     path('studentapi/<int:pk>', views3.StudentRetriveUpdateDestroy.as_view()),
# ]

#**************For ViewSet******************
# from django.contrib import admin
# from django.urls import path, include
# from api import viewSet
# from rest_framework.routers import DefaultRouter

# # Creating  Router Object
# router = DefaultRouter()

# # Register StudentViewSet with Router
# router.register('studetapi', viewSet.StudentViewSet, basename='student')



# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('',include(router.urls)),
   
# ]


#************For ModelViewSet**************

from django.contrib import admin
from django.urls import path, include
from api import modelViewSet
from rest_framework.routers import DefaultRouter

# Creating  Router Object
router = DefaultRouter()

# Register StudentViewSet with Router
# router.register('studetapi', modelViewSet.StudentModelViewSet, basename='student'),

# for read only model view set
router.register('studetapi', modelViewSet.StudentReadOnlyModelViewSet, basename='student')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include(router.urls)),
   
]