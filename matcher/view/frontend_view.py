from django.shortcuts import render


def Home(request):
    """
    Custom view to render the frontend homepage.
    """
    return render(request, 'home.html')

def CheckMatcher(request):
    """
    Custom view to render the frontend homepage.
    """
    return render(request, 'matcher_with_captcha.html')

def CreatePerson(request):
    """
    Custom view to render the frontend homepage.
    """
    return render(request, 'create_person.html')

def Result(request):
    """
    Custom view to render the frontend homepage.
    """
    return render(request, 'result.html')

def ShowAdd(request):
    """
    Custom view to render the frontend homepage.
    """
    return render(request, 'add_success.html')

def GetInfo(request):
    """
    Custom view to render the frontend homepage.
    """
    return render(request, 'get_info.html')