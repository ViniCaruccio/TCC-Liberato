from django import forms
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