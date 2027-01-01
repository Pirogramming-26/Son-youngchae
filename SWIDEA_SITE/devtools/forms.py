from django import forms
from .models import DevTool


class DevToolForm(forms.ModelForm):
    class Meta:
        model = DevTool
        fields = ['name', 'kind', 'content']

        labels = {
            'name': '개발툴 이름',
            'kind': '개발툴 종류',
            'content': '개발툴 설명',
        }

        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': '개발툴 이름을 입력해주세요',
            }),
            'kind': forms.TextInput(attrs={
                'placeholder': '예시) 프레임워크, 라이브러리',
            }),
            'content': forms.Textarea(attrs={
                'placeholder': '개발툴에 대해 설명해주세요',
                'rows': 6,
            }),
        }