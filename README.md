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
<img src="https://github.com/user-attachments/assets/e4a84eb8-4ad3-4db3-b573-ece67aae706b" width="750"> 

* Ajustes
<img src="https://github.com/user-attachments/assets/85566654-4f90-456f-beef-ca60bb6c2438" width="750">

* Controles
<img src="https://github.com/user-attachments/assets/e5c294ff-bda1-4c89-b4f7-d7b911d8be8f" width="750">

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
