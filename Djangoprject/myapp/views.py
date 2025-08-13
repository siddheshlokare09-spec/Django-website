from django.shortcuts import render

def home(request):
    message = ''
    if request.method == 'POST':
        message = request.POST.get('user_input', '')

    return render(request, 'home.html', {'message': message})
