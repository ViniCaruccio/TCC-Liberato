from django.db import models
from django.contrib.auth.models import User

class Produto(models.Model):
    nome = models.CharField(max_length=150, verbose_name="Nome do Produto")
    descricao = models.TextField(verbose_name="Descrição Resumida (Vitrine)")
    especificacoes = models.TextField(
        blank=True,
        verbose_name="Descrição Detalhada e Especificações Técnicas",
        help_text="Informações completas exibidas na página do produto (dimensões, recursos de acessibilidade, compatibilidade)."
    )
    preco = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Preço (R$)")
    imagem = models.ImageField(upload_to='produtos/', blank=True, null=True, verbose_name="Imagem Principal")
    descricao_imagem = models.CharField(
        max_length=255,
        verbose_name="Texto Alternativo da Imagem Principal (Acessibilidade)",
        help_text="Descreva a imagem principal para usuários com baixa visão ou leitores de tela."
    )
    destaque = models.BooleanField(default=False, verbose_name="Exibir na página inicial")
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Produto"
        verbose_name_plural = "Produtos"

    def __str__(self):
        return self.nome


class ImagemProduto(models.Model):
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE, related_name='imagens_extras')
    imagem = models.ImageField(upload_to='produtos/galeria/', verbose_name="Imagem Adicional")
    descricao_imagem = models.CharField(
        max_length=255,
        verbose_name="Texto Alternativo da Imagem (Acessibilidade)",
        help_text="Obrigatório para que leitores de tela descrevam esta foto."
    )

    class Meta:
        verbose_name = "Imagem Adicional"
        verbose_name_plural = "Imagens Adicionais"

    def __str__(self):
        return f"Foto extra de {self.produto.nome}"


class ItemCarrinho(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    sessao_key = models.CharField(max_length=40, null=True, blank=True)
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    quantidade = models.PositiveIntegerField(default=1)

    @property
    def subtotal(self):
        return self.produto.preco * self.quantidade

    def __str__(self):
        return f"{self.quantidade}x {self.produto.nome}"