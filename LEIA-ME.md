# Diretor de Reels — Brakkar Motors

Câmera de celular com a marca d'água gravada no vídeo e um roteiro de 14 planos
já na grade da música. Cada plano é **um corte**: você grava na ordem e os cortes
caem no tempo sem edição nenhuma.

## Como abrir no celular

1. No PC, dois cliques em **ABRIR-NO-CELULAR.bat**.
2. Ele mostra um endereço `https://192.168.x.x:8443/`. Deixe a janela aberta.
3. No celular, **no mesmo wi-fi**, digite esse endereço.
4. O navegador avisa que o site não é seguro. É o certificado deste PC:
   **Avançado → Continuar**. Depois **libere a câmera**.
5. No Chrome, menu → *Adicionar à tela inicial*: vira um app de tela cheia.

O `https://` não é frescura. Nenhum navegador de celular abre a câmera para uma
página em `http://` comum — essa é a única razão do certificado e do .bat.

## O que ele faz

| | |
|---|---|
| **Marca d'água** | nome + WhatsApp com o mesmo desenho das capas do projeto (`build/capa.py`, `def assinatura`): mesma fonte, mesmos corpos, mesmo halo escuro atrás da letra, **gravada no arquivo**. O halo não é enfeite — sem ele o branco some em para-brisa, capô claro e céu. Canto, força e logo em PNG ficam em Ajustes. |
| **Roteiro** | 14 planos, 66 tempos, 33,56 s a 118 BPM. Cada um diz o que enquadrar, qual o movimento da câmera e em que altura. |
| **Alvo na tela** | os cantos mostram onde o carro tem de ficar. Mudam de branco para vermelho enquanto grava. |
| **Área do Instagram** | a faixa escura de baixo e a coluna da direita são o que o app cobre com nome, legenda e botões. Nada que importa ali. |
| **Nível** | avisa quando o telefone está caindo para um lado. |
| **Metrônomo** | quatro batidas de contagem e depois o tempo da música, para o movimento terminar junto com o corte. |
| **Corte automático** | para sozinho no fim do plano, com 0,6 s de folga (desligável). |

Grava **sem áudio**, de propósito: vento no microfone não tem conserto e a música
entra depois.

## Depois de filmar

Em **Entregar**, *Baixar tudo* traz os clipes numerados, o `roteiro.txt` e o
`montar.bat`. Jogue os três na mesma pasta no PC e dê dois cliques no .bat:
ele apara cada clipe no tempo exato do corte e cola tudo em **bruto.mp4**,
1080×1920, 30 fps, no encode documentado do projeto (H.264 high, CRF 22,
maxrate 6500k). Daí entram a música e os textos pelo pipeline em Python.

Precisa do **ffmpeg no PATH** — o mesmo que o projeto já usa.

## Arquivos

| arquivo | o que é |
|---|---|
| `index.html` | o app inteiro, um arquivo só, com a Bahnschrift condensada embutida (17 KB). Vai embutida porque o celular filma em pátio, às vezes sem internet, e fonte que não carrega grava a marca d'água em outra letra |
| `manifest.json` | faz ele instalar como app na tela inicial |
| `servir.py` | servidor HTTPS da rede de casa |
| `ABRIR-NO-CELULAR.bat` | roda o servidor |
| `cert.pem`, `key.pem` | criados no primeiro uso. **Não publique nem versione** |

## Ajustar o roteiro

Os planos estão na lista `PLANOS`, no começo do `<script>` do `index.html`.
`tempos` é a duração em batidas; `alvo` é onde o assunto fica, em fração do
quadro de 1080×1920; `mov` escolhe a seta. Mudar o BPM em Ajustes recalcula
tudo — os planos continuam somando 66 tempos.

## O que ele não resolve

A câmera do navegador entrega menos que o app nativo do telefone: sem
estabilização boa, sem 4K, sem HDR. Para o Reels em 1080×1920 serve, e o que se
ganha em enquadramento e tempo de corte vale mais que o que se perde em sensor.
Se um plano pedir qualidade máxima — o carro andando, por exemplo — filme no app
nativo **em pé** e entre com ele na pasta, com o nome na ordem certa.
