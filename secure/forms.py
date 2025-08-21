from django import forms


class LoginForm(forms.Form):
    username = forms.CharField(
        max_length=50,
        required=True,
        widget=forms.TextInput(
            attrs={
                'id': 'typeUsername',
                'class': 'form-control form-control-lg'
                   })
    )
    password = forms.CharField(
        max_length=50,
        required=True,
        widget=forms.PasswordInput(attrs={
            'id': 'typePass',
            'class': 'form-control form-control-lg'
        })
    )


class SearchForm(forms.Form):
    keyword = forms.CharField(
        max_length=20,
        required=False,
        widget=forms.TextInput(attrs={
            'id': 'typeUsername',
            'class': 'form-control-lg',
            'placeholder': "Search"}
        )
    )