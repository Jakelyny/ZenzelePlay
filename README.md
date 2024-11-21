# ZenzeléPlay

A aplicação consiste no desenvolvimento de um protótipo que utiliza inteligência artificial para tornar o jogo `**Minecraft**` mais acessível por meio de um `**Controle Facial e Sonoro**`. O objetivo é permitir que usuários com limitações de mobilidade ou dificuldade no uso de controles convencionais possam interagir com o jogo utilizando expressões faciais, piscadas e comandos de voz.

O protótipo busca avaliar a eficácia, precisão e usabilidade do sistema, coletando feedback dos participantes sobre sua experiência, os desafios encontrados e sugestões de melhorias para tornar a aplicação mais inclusiva e funcional. O teste também explora a adaptação dos jogadores ao controle alternativo, bem como o potencial do sistema para uso regular em ambientes de entretenimento e acessibilidade.

`**ZenzeléPlay**`, no contexto do protótipo carrega o conceito de `**autonomia**`, especialmente alinhado à ideia de inclusão e acessibilidade. O termo evoca uma sensação de `**autossuficiência**` e `**controle individual**`, que é a motivação em permitir que jogadores com limitações de mobilidade tenham total controle sobre o jogo usando apenas comandos faciais e sonoros.

`**Zenzelé**` é uma palavra com origem na língua Zulu, uma das principais línguas bantu da África do Sul que significa literalmente `**"faça você mesmo"**`. Em muitos contextos africanos, especialmente na filosofia Ubuntu que se centraliza na comunidade e `**humanidade compartilhada**`, o termo pode simbolizar a `**capacidade de agir de forma independente enquanto contribui para o bem coletivo**`.

<br/>

<hr>

<br/>
 
Este projeto requer o Python 3.10.11, para isso basta usar: 
```
curl -o python-installer.exe https://www.python.org/ftp/python/3.10.11/python-3.10.11-amd64.exe
```

Caso queira adicionar o Python ao PATH automaticamente, execute:
```
python-installer.exe /quiet InstallAllUsers=1 PrependPath=1
```

Caso não tenha o pip instalado pode usar o comando:
```
curl -o get-pip.py https://bootstrap.pypa.io/get-pip.py
python get-pip.py
```

Com o Python e o pip instalados, agora é possível instalar as dependências necessárias para o projeto. Para isso no diretório `zenzelePlay-code`, execute:
```
pip install -r requirements.txt
```

Caso queira confirmar se as bibliotecas foram instaladas na versão correta basta apenas executar o comando:
```
pip list
```

Verifique se as seguintes bibliotecas estão presentes, com as versões indicadas:


> SpeechRecognition 3.10.3
> <br/>keyboard          0.13.5
> <br/>mediapipe         0.10.11
> <br/>numpy             1.26.4
> <br/>opencv-python     4.9.0.80
> <br/>pillow            10.3.0
> <br/>PyAutoGUI         0.9.54
> <br/>PyDirectInput     1.0.4
> <br/>scipy             1.12.0


<br/>

<hr>

<br/>
