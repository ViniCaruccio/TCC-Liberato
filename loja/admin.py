from django.contrib import admin
from .models import Produto, ImagemProduto, ItemCarrinho

class ImagemProdutoInline(admin.TabularInline):
    model = ImagemProduto
    extra = 2

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'preco', 'destaque', 'criado_em')
    list_filter = ('destaque',)
    search_fields = ('nome', 'descricao')
    inlines = [ImagemProdutoInline]

admin.site.register(ItemCarrinho)