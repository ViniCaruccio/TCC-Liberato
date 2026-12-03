from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Produto, ImagemProduto


class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = ['nome', 'descricao', 'especificacoes', 'preco', 'imagem', 'descricao_imagem', 'destaque']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Ex.: Teclado Mecânico Alto Contraste'}),
            'descricao': forms.Textarea(attrs={'class': 'form-input', 'rows': 2, 'placeholder': 'Resumo exibido nos cards da loja'}),
            'especificacoes': forms.Textarea(attrs={'class': 'form-input', 'rows': 5, 'placeholder': 'Detalhes completos, medidas, conexões e recursos assistivos'}),
            'preco': forms.NumberInput(attrs={'class': 'form-input', 'step': '0.01', 'placeholder': '0.00'}),
            'imagem': forms.ClearableFileInput(attrs={'class': 'form-input'}),
            'descricao_imagem': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Descreva a imagem principal para leitores de tela'}),
        }


class ImagemProdutoForm(forms.ModelForm):
    class Meta:
        model = ImagemProduto
        fields = ['imagem', 'descricao_imagem']
        widgets = {
            'imagem': forms.ClearableFileInput(attrs={'class': 'form-input'}),
            'descricao_imagem': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Descreva esta imagem adicional (ex.: detalhe das teclas ampliadas)'}),
        }


class CadastroUsuarioForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        label="E-mail",
        help_text="Informe um endereço de e-mail válido.",
        widget=forms.EmailInput(attrs={
            'class': 'form-input',
            'autocomplete': 'email',
            'placeholder': 'exemplo@email.com'
        })
    )
    first_name = forms.CharField(
        required=True,
        label="Nome completo",
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'autocomplete': 'name',
            'placeholder': 'Como gostaria de ser chamado(a)'
        })
    )

    class Meta:
        model = User
        fields = ('username', 'first_name', 'email')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-input'
        self.fields['username'].widget.attrs['autocomplete'] = 'username'
        self.fields['password1'].widget.attrs['autocomplete'] = 'new-password'
        self.fields['password2'].widget.attrs['autocomplete'] = 'new-password'

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError("Este nome de usuário já está em uso. Escolha outro nome.")
        return username