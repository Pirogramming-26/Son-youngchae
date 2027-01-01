from django.db import models

class DevTool(models.Model):
    name = models.CharField(max_length=50)
    kind = models.CharField(max_length=50)
    content = models.TextField()

    # 객체의 name값을 문자열로 반환!
    def __str__(self):
        return self.name