from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import Produto, ItemCarrinho
from django.contrib.auth.decorators import user_passes_test
from .forms import ProdutoForm, ImagemProdutoForm

def _get_itens_carrinho(request):
    if request.user.is_authenticated:
        return ItemCarrinho.objects.filter(usuario=request.user)
    if not request.session.session_key:
        request.session.create()
    return ItemCarrinho.objects.filter(sessao_key=request.session.session_key)

def index(request):
    produtos_destaque = Produto.objects.filter(destaque=True)
    total_itens = sum(item.quantidade for item in _get_itens_carrinho(request))
    return render(request, 'loja/index.html', {
        'produtos': produtos_destaque,
        'total_itens': total_itens
    })

def produtos(request):
    busca = request.GET.get('q', '')
    lista_produtos = Produto.objects.all()
    if busca:
        lista_produtos = lista_produtos.filter(nome__icontains=busca)
    total_itens = sum(item.quantidade for item in _get_itens_carrinho(request))
    return render(request, 'loja/produtos.html', {
        'produtos': lista_produtos,
        'busca': busca,
        'total_itens': total_itens
    })

def adicionar_carrinho(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)
    if request.user.is_authenticated:
        item, criado = ItemCarrinho.objects.get_or_create(usuario=request.user, produto=produto)
    else:
        if not request.session.session_key:
            request.session.create()
        item, criado = ItemCarrinho.objects.get_or_create(
            sessao_key=request.session.session_key, produto=produto
        )
    
    if not criado:
        item.quantidade += 1
        item.save()
        
    messages.success(request, f'"{produto.nome}" foi adicionado ao seu carrinho.')
    return redirect(request.META.get('HTTP_REFERER', 'index'))

def ver_carrinho(request):
    itens = _get_itens_carrinho(request)
    total_valor = sum(item.subtotal for item in itens)
    total_itens = sum(item.quantidade for item in itens)
    return render(request, 'loja/carrinho.html', {
        'itens': itens,
        'total_valor': total_valor,
        'total_itens': total_itens
    })

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Bem-vindo(a), {user.username}!')
            return redirect('index')
        else:
            messages.error(request, 'Usuário ou senha inválidos. Verifique os dados e tente novamente.')
    return render(request, 'loja/login.html')

def logout_view(request):
    logout(request)
    messages.info(request, 'Você saiu da sua conta.')
    return redirect('index')

def remover_carrinho(request, item_id):
    item = get_object_or_404(ItemCarrinho, id=item_id)
    nome_produto = item.produto.nome
    item.delete()
    messages.success(request, f'"{nome_produto}" foi removido do carrinho.')
    return redirect('carrinho')    

def _is_admin(user):
    return user.is_authenticated and user.is_staff

@user_passes_test(_is_admin, login_url='login')
def cadastrar_produto(request):
    if request.method == 'POST':
        form = ProdutoForm(request.POST, request.FILES)
        if form.is_valid():
            produto = form.save()
            messages.success(request, f'Produto "{produto.nome}" cadastrado com sucesso!')
            return redirect('produtos')
        else:
            messages.error(request, 'Verifique os campos destacados abaixo e tente novamente.')
    else:
        form = ProdutoForm()

    total_itens = sum(item.quantidade for item in _get_itens_carrinho(request))
    return render(request, 'loja/cadastrar_produto.html', {
        'form': form,
        'total_itens': total_itens
    })

def detalhe_produto(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)
    total_itens = sum(item.quantidade for item in _get_itens_carrinho(request))
    form_imagem = ImagemProdutoForm() if (request.user.is_authenticated and request.user.is_staff) else None

    return render(request, 'loja/detalhe_produto.html', {
        'produto': produto,
        'total_itens': total_itens,
        'form_imagem': form_imagem,
    })

@user_passes_test(_is_admin, login_url='login')
def adicionar_imagem_produto(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)
    if request.method == 'POST':
        form = ImagemProdutoForm(request.POST, request.FILES)
        if form.is_valid():
            nova_imagem = form.save(commit=False)
            nova_imagem.produto = produto
            nova_imagem.save()
            messages.success(request, 'Nova imagem adicionada à galeria do produto!')
        else:
            messages.error(request, 'Preencha a imagem e a descrição de acessibilidade.')
    return redirect('detalhe_produto', produto_id=produto.id)    