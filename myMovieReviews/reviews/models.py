from django.db import models


class Director(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Review(models.Model):
    GENRE_CHOICES = [
        ('action', '액션'),
        ('comedy', '코미디'),
        ('drama', '드라마'),
        ('romance', '로맨스'),
        ('thriller', '스릴러'),
        ('horror', '공포'),
        ('sf', 'SF'),
        ('fantasy', '판타지'),
        ('animation', '애니메이션'),
        ('etc', '기타'),
    ]

    title = models.CharField(max_length=200)
    release_year = models.PositiveIntegerField()
    director = models.ForeignKey(
        Director,
        on_delete=models.CASCADE,
        related_name='reviews'
    )
    actors = models.CharField(max_length=200)
    genre = models.CharField(max_length=30, choices=GENRE_CHOICES)
    rating = models.DecimalField(max_digits=2, decimal_places=1)
    runtime = models.PositiveIntegerField()
    content = models.TextField()
    poster_url = models.URLField(max_length=500, blank=True)

    def __str__(self):
        return self.title