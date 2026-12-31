from django.shortcuts import render, get_object_or_404
from .models import Review, Director


def review_list(request):
    reviews = Review.objects.all()

    search = request.GET.get('search', '')
    genre = request.GET.get('genre', '')
    sort = request.GET.get('sort', 'title')

    if search:
        reviews = reviews.filter(title__icontains=search)

    if genre:
        reviews = reviews.filter(genre=genre)

    sort_options = {
        'title': 'title',
        'rating': '-rating',
        'runtime': 'runtime',
    }

    reviews = reviews.order_by(
        sort_options.get(sort, 'title')
    )

    context = {
        'reviews': reviews,
        'search': search,
        'genre': genre,
        'sort': sort,
        'genre_choices': Review.GENRE_CHOICES,
    }

    return render(request, 'reviews/review_list.html', context)


def review_detail(request, pk):
    review = get_object_or_404(Review, pk=pk)

    context = {
        'review': review,
        'hours': review.runtime // 60,
        'minutes': review.runtime % 60,
    }

    return render(request, 'reviews/review_detail.html', context)


def director_detail(request, pk):
    director = get_object_or_404(Director, pk=pk)

    context = {
        'director': director,
        'reviews': director.reviews.all(),
    }

    return render(request, 'reviews/director_detail.html', context)