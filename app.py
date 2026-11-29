from flask import Flask
app = Flask(__name__)

TEXTO = """
<html>
<head><meta charset="utf-8"></head>
<body style="font-family:Arial; padding:20px;">

<h1>O MENINO-VENTO</h1>

<button onclick="lerTexto()" style="padding:15px; font-size:18px; background:#FFD700; border:none; border-radius:10px;">🔊 Ouvir Capítulo</button>
<button onclick="pararTexto()" style="padding:15px; font-size:18px; border-radius:10px;">⏹️ Parar</button>

<div id="conteudo">
<p>No chão do mundo, sem relógio ou nome, um menino-vento que ninguém batizou.</p>
<p>Ele via o mundo lá de dentro, de onde nenhum olhar alcança.</p>
</div>

<script>
function lerTexto() {
  window.speechSynthesis.cancel();
  let texto = document.getElementById('conteudo').innerText;
  let fala = new SpeechSynthesisUtterance(texto);
  fala.lang = 'pt-BR';
  fala.rate = 0.9;
  window.speechSynthesis.speak(fala);
}
function pararTexto() {
  window.speechSynthesis.cancel();
}
</script>

</body>
</html>
"""
function lerTexto() {
  let texto = document.body.innerText;
  let fala = new SpeechSynthesisUtterance(texto);
  fala.lang = 'pt-BR';
  fala.rate = 0.9;
  window.speechSynthesis.speak(fala);
}
function pararTexto() {
  window.speechSynthesis.cancel();
}
</script>
TEXTO = """No chão do mundo, sem relógio ou nome,
um menino-vento que ninguém batizou.
Suas pegadas não guardam a sombra,
seu passado é um campo que nunca florou.

Acordou vivo num dia sem data,
mãos pequenas na grama, o céu cor de anil.
Uma rosa branca tremia no orvalho
como um segredo pronto a se abrir.

Foi tocar na pétala – um gesto apenas –
quando o céu se rasgou em trovão primordial.
Não era raiva, mas uma lei mais antiga:
“Não colhas, menino, essa flor imortal.”

Desde então vaga entre becos e estradas,
traz na palma a lembrança de um quase prazer.
Não envelhece, não fixa morada,
cada cidade o vê nascer e morrer.

Dizem que os ventos o trazem à noite,
que seu choro é a chuva sem explicação.
Ele só sabe que o tempo não passa,
e que a rosa branca ainda cresce em vão.

Sem mãe, sem berço, sem primeiro grito,
apenas o trovão como um pai.
Caminha o mundo num loop infinito:
o garoto que nunca pôde, enfim, desabrochar.

Ele não entende por que sofre por não saber de onde veio ou para onde vai,e os ventos do acaso vão lhe levar.

O menino para no meio da ponte,
sob um céu que não é seu nem de ninguém.
Olha o rio levar folhas e horas
e pergunta pro vento: De onde é que eu vim?

O vento só sopra. Não tem resposta.
Mas ergue poeira, revolve o quintal
de um mundo que nunca lhe deu certidão,
só estradas sem placa, só noite sem sal.



Ele senta num banco de praça estrangeira,
rosto lavado de lua e com fé.
Dentro do peito, um buraco que cresce
cada vez que uma casa acende um café.

Por que doeu, se nunca tive ninho?
Por que busco colo, se nunca me dei?
Os ventos do acaso o empurram sozinho
como um barco que nunca atracou.

E a resposta é um eco sem parede:
não se sofre por falta de chão,
mas por dentro saber, mesmo sem saber,
que se é feito de espuma e de um vago trovão.

Ele chora. Mas o pranto não molha
o asfalto. Evapora. Vira névoa, talvez.
E o menino segue, sem nunca saber
se a saudade que tem é de algo que nunca fez.

Só o que lhe dá um pouco de paz de espírito quando está tocando a sua velha harmônica que ganhou em um sonho de seu pai.
Compondo músicas aleatórias que vêm e vão na sua cabeça como a sua vida sem o porquê e nem a razão; então deitado olhando o céu nublado dá o tom em Ré no instrumento de mão e canta:

Eu sou apenas um pássaro de olhos vermelhos e penas azuis andando, andando apressado em mundos escuros em busca da luz

O mundo é vento, e ele é o eco.
A harmônica repousa na palma da mão.
Ele sopra um ré – a nota mais pura –
e o céu nublado vira um clarão.
Cantando novamente em diferente versão:

“Eu sou apenas um pássaro de olhos vermelhos,
penas azuis que o tempo molhou.
Ando apressado por mundos escuros,
em busca da luz que nunca encontrou.”

A música vem sem pedir licença,
como a chuva que insiste em molhar o que já está molhado.
Cada nota é uma esquina sem placa,
cada verso, um beco sem ter sido andado.

Ele não quer saber de onde vieram as notas,
nem por que o ré dói tão certo no peito.
Só quer que a melodia dure
o tempo de um soluço perfeito.

E deitado às margens do asfalto, a harmônica nos lábios,
os olhos fechados sobre o céu que não clareia,
ele se sente, enfim, sem perguntas.
Um pássaro azul que a noite nomeia.

“Não tenho ninho, não tenho rota,
mas tenho essa nota que o vento não leva.
Sou o andarilho que a própria fuga aprova:
quem busca a luz já é um pouco de treva.”

O relâmpago e trovão não vêm mais.
A tempestade se vai.
Só um silêncio manso.
E ele toca até o último acorde sumir.
Não há paz mais funda que a de quem aceita:
não saber é também existir.
"""
@app.route('/')
def livro():
    texto_html = TEXTO.replace("\n\n", "</p><p>").replace("\n", "<br>")
    # acha a primeira imagem da pasta
    imgs = [f for f in os.listdir('.') if f.lower().endswith(('.jpg','.jpeg','.png','.webp'))]
    img = imgs[0] if imgs else ""
    return f"""
    <html><head><meta name='viewport' content='width=device-width, initial-scale=1'>
    <style>
    body{{background:#0a0a12;color:#f5f0e6;font-family:Georgia,serif;margin:0;padding:0}}
    .capa{{width:100%;display:block}}
    .livro{{max-width:650px;margin:auto;padding:30px 22px 60px}}
    h1{{font-size:32px;text-align:center;letter-spacing:2px;margin:10px 0 2px}}
    .sub{{text-align:center;color:#ff4d4d;letter-spacing:3px;font-size:12px;margin-bottom:30px}}
    p{{font-size:19px;line-height:1.8;text-align:left;margin-bottom:26px}}
    .fim{{text-align:center;margin-top:40px;color:#888;font-size:14px}}
    </style></head><body>
    <img class='capa' src='/{img}'>
    <div class='livro'><h1>O MENINO-VENTO</h1><div class='sub'>KENNEDY FROTA • CAPÍTULO 1</div>
    <p>{texto_html}</p>
    <div class='fim'>— continua —</div></div></body></html>
    """
@app.route('/<path:nome>')
def arquivo(nome):
    return send_from_directory('.', nome)
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
