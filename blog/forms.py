from django import forms
from django.utils import timezone
from django.utils.translation import gettext_lazy as _
from .models import Profile, Post, Comment

class LoginForm(forms.Form):
    login = forms.CharField(label=_("Login:"))
    password = forms.CharField(widget=forms.PasswordInput, label=_("Password"))

class RegisterForm(forms.ModelForm):
    login = forms.CharField(label=_("Login:"))
    password = forms.CharField(widget=forms.PasswordInput, label=_("Password"))
    password_confirm = forms.CharField(widget=forms.PasswordInput, label=_("Confirm password"))
    mail = forms.CharField(label=_("Mail"))
    nickname = forms.CharField(label=_("Nickname"))
    picture = forms.ImageField(label=_("Avatar"), required=False)
    birthday = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),
        label=_("Date of birth"),
        required=False
    )

    class Meta:
        model = Profile
        fields = ['login', 'password', 'password_confirm', 'mail', 'nickname', 'picture', 'birthday', 'gender']

    def clean_birthday(self):
        birthday = self.cleaned_data.get('birthday')
        if birthday and birthday > timezone.localdate():
            raise forms.ValidationError(_("Date of birth can't be in the future."))
        return birthday

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        password_confirm = cleaned_data.get("password_confirm")
        if password != password_confirm:
            raise forms.ValidationError(_("Passwords don't match."))
        return cleaned_data

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['topic', 'text']
        widgets = {
            'topic': forms.TextInput(attrs={'placeholder': _("Topic"), 'required': True}),
            'text': forms.Textarea(attrs={'placeholder': _("Text"), 'rows': 5, 'required': True}),
        }

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={
                'placeholder': _("Your comment"),
                'rows': 2,
                'style': 'width:100%; resize:vertical;',
                'required': True,
            })
        }