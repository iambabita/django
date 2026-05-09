from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def home(request):
    return HttpResponse("Hello i am learning django.")

def PrintMyName(request):
    return HttpResponse("My Name is......")

def PrintMyAge(request):
    return HttpResponse("My age is 22")


def EligibleForVote(request, age):
    if age>= 18:
        return HttpResponse("You are eligible for vote")
    else:
        return HttpResponse("You not eligible for vote")
