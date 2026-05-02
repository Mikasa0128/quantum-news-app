from django.shortcuts import render

def index(request):
    # HTMLに渡したいデータがあればここ（辞書形式）に書きます
    context = {
        'message': 'Hello World! テンプレートから表示しています。',
    }
    # renderの第2引数に、先ほど作ったパスを指定します
    return render(request, 'news_app/index.html', context)