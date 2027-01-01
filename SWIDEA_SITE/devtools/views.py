from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from .models import DevTool
from .forms import DevToolForm


# 개발툴 목록
def devtool_list(request):
    devtools = DevTool.objects.all().order_by('name')

    return render(request, 'devtools/list.html', {
        'devtools': devtools,
    })


# 개발툴 상세
def devtool_detail(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)
    ideas = devtool.ideas.all().order_by('-created_at')

    return render(request, 'devtools/detail.html', {
        'devtool': devtool,
        'ideas': ideas,
    })


# 개발툴 등록
@login_required
def devtool_create(request):
    if request.method == 'POST':
        form = DevToolForm(request.POST)

        if form.is_valid():
            devtool = form.save()
            return redirect('devtools:detail', pk=devtool.pk)
    else:
        form = DevToolForm()

    return render(request, 'devtools/form.html', {
        'form': form,
    })


# 개발툴 수정
@login_required
def devtool_update(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)

    if request.method == 'POST':
        form = DevToolForm(request.POST, instance=devtool)

        if form.is_valid():
            form.save()
            return redirect('devtools:detail', pk=devtool.pk)
    else:
        form = DevToolForm(instance=devtool)

    return render(request, 'devtools/form.html', {
        'form': form,
        'devtool': devtool,
    })


# 개발툴 삭제
@login_required
@require_POST
def devtool_delete(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)
    devtool.delete()

    return redirect('devtools:list')