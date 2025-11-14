from django.shortcuts import render, redirect
from .models import ToDo
from .forms import TodoForm



from django.shortcuts import render, redirect
from .models import ToDo

def add_todo(request):
    if request.method == "POST":
        title = request.POST.get('title')
        description = request.POST.get('description')
        finish_data = request.POST.get('finish_data') 
        choise = request.POST.get('choise')
        image = request.FILES.get('image')

        if title and finish_data:
            ToDo.objects.create(
                title=title,
                description=description,
                finish_data=finish_data,
                choise=choise,
                image=image
            )
            return redirect('todo:todo_list')

    return render(request, 'app/add_todo.html')


def todo_list(request):
    todos = ToDo.objects.all().order_by('-start_data')
    return render(request, 'app/todo_list.html', {'todos': todos})