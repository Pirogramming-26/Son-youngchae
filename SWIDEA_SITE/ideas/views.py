from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.http import JsonResponse
from django.db.models import Count, Q, F, Exists, OuterRef, Value, BooleanField
from django.core.paginator import Paginator

from .models import Idea, IdeaStar
from .forms import IdeaForm


# 아이디어 공통 조회
def get_ideas(user):
    ideas = Idea.objects.select_related(
        'author', 'devtool'
    ).annotate(
        star_count=Count('stars')
    )

    if user.is_authenticated:
        ideas = ideas.annotate(
            is_starred=Exists(
                IdeaStar.objects.filter(
                    user=user,
                    idea=OuterRef('pk')
                )
            )
        )
    else:
        ideas = ideas.annotate(
            is_starred=Value(False, output_field=BooleanField())
        )

    return ideas


# 아이디어 목록
def idea_list(request):
    ideas = get_ideas(request.user)

    # 검색
    query = request.GET.get('q', '').strip()

    if query:
        ideas = ideas.filter(
            Q(title__icontains=query) |
            Q(devtool__name__icontains=query)
        )

    # 정렬
    sort = request.GET.get('sort', 'latest')

    sort_options = {
        'latest': ('-created_at', '-pk'),
        'oldest': ('created_at', 'pk'),
        'name': ('title', 'pk'),
        'stars': ('-star_count', '-created_at', '-pk'),
        'interest': ('-interest', '-created_at', '-pk'),
    }

    ideas = ideas.order_by(
        *sort_options.get(sort, sort_options['latest'])
    )

    # 페이지네이션
    paginator = Paginator(ideas, 4)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'ideas': page_obj,
        'page_obj': page_obj,
        'sort': sort,
        'query': query,
        'total_count': paginator.count,
    }

    # AJAX 검색 요청
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return render(request, 'components/idea_list.html', context)

    return render(request, 'ideas/list.html', context)


# 아이디어 상세
def idea_detail(request, pk):
    idea = get_object_or_404(
        get_ideas(request.user),
        pk=pk
    )

    return render(request, 'ideas/detail.html', {
        'idea': idea,
    })


# 아이디어 등록
@login_required
def idea_create(request):
    if request.method == 'POST':
        form = IdeaForm(request.POST, request.FILES)

        if form.is_valid():
            idea = form.save(commit=False)
            idea.author = request.user
            idea.save()

            return redirect('ideas:detail', pk=idea.pk)
    else:
        form = IdeaForm()

    return render(request, 'ideas/form.html', {
        'form': form,
    })


# 아이디어 수정
@login_required
def idea_update(request, pk):
    idea = get_object_or_404(
        Idea,
        pk=pk,
        author=request.user
    )

    if request.method == 'POST':
        form = IdeaForm(
            request.POST,
            request.FILES,
            instance=idea
        )

        if form.is_valid():
            form.save()

            return redirect('ideas:detail', pk=idea.pk)
    else:
        form = IdeaForm(instance=idea)

    return render(request, 'ideas/form.html', {
        'form': form,
        'idea': idea,
    })


# 아이디어 삭제
@login_required
@require_POST
def idea_delete(request, pk):
    idea = get_object_or_404(
        Idea,
        pk=pk,
        author=request.user
    )

    idea.delete()

    return redirect('ideas:list')


# 찜하기 / 찜 취소
@login_required
@require_POST
def toggle_star(request, pk):
    idea = get_object_or_404(Idea, pk=pk)

    star, created = IdeaStar.objects.get_or_create(
        user=request.user,
        idea=idea
    )

    if not created:
        star.delete()

    return JsonResponse({
        'is_starred': created,
        'star_count': idea.stars.count(),
    })


# 관심도 증가 / 감소
@login_required
@require_POST
def update_interest(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    action = request.POST.get('action')

    if action == 'increase':
        Idea.objects.filter(pk=pk).update(
            interest=F('interest') + 1
        )

    elif action == 'decrease':
        Idea.objects.filter(
            pk=pk,
            interest__gt=0
        ).update(
            interest=F('interest') - 1
        )

    else:
        return JsonResponse({
            'error': '잘못된 요청입니다.'
        }, status=400)

    idea.refresh_from_db()

    return JsonResponse({
        'interest': idea.interest,
    })


# 마이페이지
@login_required
def mypage(request):
    tab = request.GET.get('tab', 'created')

    ideas = get_ideas(request.user)

    if tab == 'starred':
        ideas = ideas.filter(is_starred=True)
    else:
        tab = 'created'
        ideas = ideas.filter(author=request.user)

    ideas = ideas.order_by('-created_at', '-pk')

    paginator = Paginator(ideas, 4)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'ideas': page_obj,
        'page_obj': page_obj,
        'tab': tab,
        'total_count': paginator.count,
        'created_count': request.user.ideas.count(),
        'starred_count': request.user.idea_stars.count(),
    }

    return render(request, 'ideas/mypage.html', context)