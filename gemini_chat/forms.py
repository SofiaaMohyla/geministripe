from django import forms

class ChatForm(forms.Form):
    message = forms.CharField(required=False, max_length=4000)
