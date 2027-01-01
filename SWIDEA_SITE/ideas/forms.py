from django import forms
from .models import Idea


class IdeaForm(forms.ModelForm):
    class Meta:
        model = Idea
        fields = ['title', 'image', 'content', 'interest', 'devtool']

        labels = {
            'title': '아이디어 제목',
            'image': '대표 이미지',
            'content': '아이디어 설명',
            'interest': '관심도',
            'devtool': '개발툴',
        }

        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': '아이디어 제목을 입력해주세요',
            }),
            'image': forms.FileInput(attrs={
                'accept': 'image/*',
            }),
            'content': forms.Textarea(attrs={
                'placeholder': '아이디어를 자유롭게 설명해주세요',
                'rows': 6,
            }),
            'interest': forms.NumberInput(attrs={
                'min': 0,
                'placeholder': '관심도를 입력해주세요',
            }),
            'devtool': forms.Select(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['devtool'].empty_label = '개발툴을 선택해주세요'
        self.fields['devtool'].required = True