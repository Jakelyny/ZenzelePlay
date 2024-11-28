# ZenzeléPlay

 <br/>
 <br/>

A aplicação consiste no desenvolvimento de um protótipo que utiliza inteligência artificial para tornar o jogo `Minecraft` mais acessível por meio de um `Controle Facial e Sonoro`. O objetivo é permitir que usuários com limitações de mobilidade ou dificuldade no uso de controles convencionais possam interagir com o jogo utilizando expressões faciais, piscadas e comandos de voz.

O protótipo busca avaliar a eficácia, precisão e usabilidade do sistema, coletando feedback dos participantes sobre sua experiência, os desafios encontrados e sugestões de melhorias para tornar a aplicação mais inclusiva e funcional. O teste também explora a adaptação dos jogadores ao controle alternativo, bem como o potencial do sistema para uso regular em ambientes de entretenimento e acessibilidade.

`ZenzeléPlay`, no contexto do protótipo carrega o conceito de `autonomia`, especialmente alinhado à ideia de inclusão e acessibilidade. O termo evoca uma sensação de `autossuficiência` e `controle individual`, que é a motivação em permitir que jogadores com limitações de mobilidade tenham total controle sobre o jogo usando apenas comandos faciais e sonoros.

`Zenzelé` é uma palavra com origem na língua Zulu, uma das principais línguas bantu da África do Sul que significa literalmente `"faça você mesmo"`. Em muitos contextos africanos, especialmente na filosofia Ubuntu que se centraliza na comunidade e `humanidade compartilhada`, o termo pode simbolizar a `capacidade de agir de forma independente enquanto contribui para o bem coletivo`.

<br/>
<hr>
<br/>

## Comandos

VOZ
* `Fica pulando:` Espaço mantido
* `Fica agachado:` Shift mantido
* `Agachar:` Shift
* `Pulo:` Espaço
* `Correr:` W + Ctrl 
* `Andar frente:` W mantido
* `Andar atrás:` S mantido
* `Parou:` Encerra andar e correr
* `Número 1, número 2… :` Muda Hotbar
* `Menu:` E
* `Lixo:` Q
* `Sair:` Esc
* `Acabou a play:` Encerra

<br/>

LINHAS

* `Linha superior:` W
* `Linha inferior:` S
* `Linha esquerda:` A
* `Linha direita:` D

<br/>

CLICK
* `Olho esquerdo:` clique esquerdo mouse
* `Olho direito:` clique direito mouse

<br/>
<hr>
<br/>

## Instalação Simplificada: Usando os Executáveis

 <br/>
 <br/>

Caso queira utilizar a aplicação diretamente pelos executáveis basta baixar no link abaixo:
> https://drive.google.com/file/d/1s-gpFxCTtojpCB1w6ZypmbgPM9mJnV2O/view?usp=sharing


<br/>

Após baixar, primeiro executar o arquivo `instalador.exe`, ele abrirá um terminal em que de forma automática fará a instalação de todas as bibliotecas e do próprio Python utilizado no protótipo:

<img src="https://github.com/user-attachments/assets/6728521d-6f9e-4c32-91ac-6a8cdceffc66" width="750"> 

<br/>
<br/>

Finalizando com sucesso o instalador, agora o arquivo `ZenzelePlay.exe` poderá ser executado, ele também abrirá um terminal para executar o painel, caso feche o terminal a aplicação será encerrada:

<img src="https://github.com/user-attachments/assets/d3ca518f-92e2-45ba-9fed-ba5a88394f04" width="750"> 


<br/>
<hr>
<br/>

## Sobre a Interface

 <br/>
 <br/>
 
A interface do ZenzelePlay foi desenvolvida com a biblioteca Tkinter para facilitar o controle do sistema de reconhecimento facial no contexto de jogos. A área de visualização da câmera permite ao usuário monitorar o enquadramento e o funcionamento da detecção facial.

Três botões principais:
* `Jogar:` Inicia o jogo configurado e ativa os controles por movimentos faciais e comandos de voz.
* `Calibragem:` Ajusta os parâmetros do reconhecimento facial, como piscadas, para personalizar a experiência.
* `Adicionar Caminho do Jogo:` Abre uma janela para selecionar o executável do jogo, salvando o caminho para execuções futuras.

<img src="https://github.com/user-attachments/assets/52dded13-bec2-456b-8a8f-f6c8b99a2e15" width="750"> 

<br/>
<hr>
<br/>

## Configuração obrigatória

 <br/>
 <br/>

Será necessário realizar os ajustes descritos abaixo no jogo Minecraft, pois a configuração padrão permite apenas o uso de periféricos, porém, desativando essa configuração é possível utilizar o protótipo normalmente no jogo.

* Menu do jogo
<img src="https://github.com/user-attachments/assets/be63a7d6-1462-4be2-835a-20fe4cfab880" width="750"> 

* Ajustes
<img src="https://github.com/user-attachments/assets/00c92c0a-2ea9-4a32-8cb8-2082d5c397e4" width="750">

* Controles
<img src="https://github.com/user-attachments/assets/c0dc899a-c618-49ed-8afe-f21f549ab34d" width="750">

* Ajustes do mouse
<img src="https://github.com/user-attachments/assets/275d6092-6ad1-4735-abb5-3fda8817c334" width="750">

<br/>
<hr>
<br/>

## Configuração Manual: Usando Diretórios

 <br/>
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

<p align="center">
<img src="https://github.com/Jakelyny/ZenzelePlay/blob/main/zenzelePlay-code/ZenzelePlay.ico" width="120"> 
</p>

<br/>
<hr>
<br/>


>Trabalho de Conclusão de Curso (TCC) apresentado ao Curso de Bacharelado em Ciência da Com-putação do Instituto Federal de Educação, Ciência e Tecnologia Sul-rio-grandense, Campus Passo Fundo, como requisito parcial para a obtenção do título de Bacharel em Ciência da Computação, na cidade de Passo Fundo, em 2024.
> <br/>
> <br/>†Autor: Jakelyny Sousa de Araújo
> <br/>‡Orientador do trabalho: Prof. Dr. Roberto Wiest
> <br/>§Co-orientador do trabalho: Prof. Me. José Antônio Oliveira de Figueiredo
